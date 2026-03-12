import os
import sqlite3
from datetime import datetime, timedelta
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv

# Load .env from project root
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env'))

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.join(BASE_DIR, 'db')

def query_db(db_name, query, params=()):
    db_path = os.path.join(DB_DIR, db_name)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

# ─── Existing Endpoints ───────────────────────────────────────

@app.route('/api/status', methods=['GET'])
def get_status():
    cold_chain = query_db('cold_chain.db', "SELECT * FROM cold_chain ORDER BY timestamp DESC LIMIT 5")
    inventory = query_db('inventory_sales.db', "SELECT * FROM inventory_sales LIMIT 10")
    hr = query_db('hr_scheduling.db', "SELECT * FROM hr_scheduling LIMIT 10")
    epidemiological = query_db('epidemiological.db', "SELECT * FROM epidemiological ORDER BY report_date DESC LIMIT 5")
    
    return jsonify({
        "cold_chain": cold_chain,
        "inventory": inventory,
        "hr": hr,
        "epidemiological": epidemiological
    })

@app.route('/api/run-analysis', methods=['POST'])
def run_analysis():
    from src.orchestrator.graph import create_pharma_graph
    graph = create_pharma_graph()
    initial_state = {
        "plans": [],
        "actions": [],
        "critiques": [],
        "status": "pending",
        "raw_data": {},
        "errors": []
    }
    result = graph.invoke(initial_state)
    return jsonify(result)

@app.route('/api/hitl/respond', methods=['POST'])
def hitl_respond():
    data = request.json
    action = data.get('action')
    item_id = data.get('id')
    print(f"HITL Decision for {item_id}: {action}")
    return jsonify({"status": "success", "message": f"Action {action} recorded."})

# ─── NEW: Alert Endpoints ─────────────────────────────────────

TEMP_THRESHOLD = 8.0
DISEASE_CASE_THRESHOLD = 50

@app.route('/api/alerts/refrigerators', methods=['GET'])
def alert_refrigerators():
    """Return fridges whose LATEST reading is above 8°C, plus count."""
    rows = query_db('cold_chain.db', """
        SELECT c.fridge_id, c.temperature_celsius, c.humidity_percent, c.batch_id, c.timestamp
        FROM cold_chain c
        INNER JOIN (
            SELECT fridge_id, MAX(timestamp) as max_ts
            FROM cold_chain GROUP BY fridge_id
        ) latest ON c.fridge_id = latest.fridge_id AND c.timestamp = latest.max_ts
        WHERE c.temperature_celsius > ?
        ORDER BY c.temperature_celsius DESC
    """, (TEMP_THRESHOLD,))
    return jsonify({"count": len(rows), "threshold": TEMP_THRESHOLD, "data": rows})

@app.route('/api/alerts/shift-gaps', methods=['GET'])
def alert_shift_gaps():
    """Detect store+date combos missing a shift type (Morning/Evening/Night)."""
    all_shift_types = ['Morning', 'Evening', 'Night']
    # Get all unique store+date combos
    combos = query_db('hr_scheduling.db', "SELECT DISTINCT store_id, shift_date FROM hr_scheduling")
    gaps = []
    for combo in combos:
        assigned = query_db('hr_scheduling.db',
            "SELECT DISTINCT shift_type FROM hr_scheduling WHERE store_id = ? AND shift_date = ?",
            (combo['store_id'], combo['shift_date']))
        assigned_types = {r['shift_type'] for r in assigned}
        for st in all_shift_types:
            if st not in assigned_types:
                gaps.append({
                    "store_id": combo['store_id'],
                    "shift_date": combo['shift_date'],
                    "missing_shift": st
                })
    return jsonify({"count": len(gaps), "data": gaps})

@app.route('/api/alerts/epidemiological', methods=['GET'])
def alert_epidemiological():
    """Diseases with cases > threshold, cross-referenced with medicine stock."""
    spikes = query_db('epidemiological.db', """
        SELECT district_id, disease_name, cases_reported, report_date
        FROM epidemiological
        WHERE cases_reported > ?
        ORDER BY cases_reported DESC
    """, (DISEASE_CASE_THRESHOLD,))

    # Cross-reference: check if any medicine stock is below reorder level
    low_stock = query_db('inventory_sales.db', """
        SELECT store_id, sku, units_in_stock, reorder_level
        FROM inventory_sales
        WHERE units_in_stock < reorder_level
    """)

    alerts = []
    for spike in spikes:
        alerts.append({
            **spike,
            "low_stock_medicines": low_stock,
            "action_required": len(low_stock) > 0
        })

    return jsonify({
        "count": len(alerts),
        "threshold": DISEASE_CASE_THRESHOLD,
        "low_stock_count": len(low_stock),
        "data": alerts
    })

@app.route('/api/alerts/expiring-medicines', methods=['GET'])
def alert_expiring_medicines():
    """Medicines expiring within 2 months from today."""
    today = datetime.now().strftime('%Y-%m-%d')
    two_months = (datetime.now() + timedelta(days=60)).strftime('%Y-%m-%d')
    rows = query_db('inventory_sales.db', """
        SELECT store_id, sku, units_in_stock, expiry_date, price_per_unit
        FROM inventory_sales
        WHERE expiry_date <= ? AND expiry_date >= ?
        ORDER BY expiry_date ASC
    """, (two_months, today))
    return jsonify({"count": len(rows), "window_end": two_months, "data": rows})

# ─── NEW: RAG Chat Endpoint ───────────────────────────────────

@app.route('/api/chat', methods=['POST'])
def chat():
    """RAG chatbot: answers questions about inventory using Gemini + DB context."""
    user_msg = request.json.get('message', '')
    if not user_msg.strip():
        return jsonify({"reply": "Please ask a question about medicines or inventory."})

    # Gather all inventory data as context
    all_inventory = query_db('inventory_sales.db', "SELECT * FROM inventory_sales")
    all_cold_chain = query_db('cold_chain.db', "SELECT * FROM cold_chain")
    all_epi = query_db('epidemiological.db', "SELECT * FROM epidemiological")
    all_hr = query_db('hr_scheduling.db', "SELECT * FROM hr_scheduling")

    context = f"""You are PharmaIQ Assistant, an AI for pharmaceutical supply chain management.
Answer using ONLY the data provided below. Be concise and specific. Today's date is {datetime.now().strftime('%Y-%m-%d')}.

=== INVENTORY DATA ===
{_format_table(all_inventory)}

=== COLD CHAIN (REFRIGERATOR) DATA ===
{_format_table(all_cold_chain)}

=== EPIDEMIOLOGICAL DATA ===
{_format_table(all_epi)}

=== STAFF SCHEDULING DATA ===
{_format_table(all_hr)}
"""

    try:
        import google.generativeai as genai
        genai.configure(api_key=os.environ.get('GOOGLE_API_KEY', ''))
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(f"{context}\n\nUser Question: {user_msg}")
        reply = response.text
    except Exception as e:
        reply = f"Sorry, I encountered an error: {str(e)}"

    return jsonify({"reply": reply})

def _format_table(rows):
    if not rows:
        return "(no data)"
    headers = list(rows[0].keys())
    lines = [" | ".join(headers)]
    for row in rows:
        lines.append(" | ".join(str(row.get(h, '')) for h in headers))
    return "\n".join(lines)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
