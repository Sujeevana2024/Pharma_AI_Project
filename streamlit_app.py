"""
PharmaIQ Command Center — Streamlit Dashboard
A professional, executive-style light dashboard for pharmaceutical supply chain monitoring.
"""
import os
import sys
import sqlite3
from datetime import datetime, timedelta

import streamlit as st
import pandas as pd

# ─── Setup ────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.join(BASE_DIR, "src", "db")
sys.path.insert(0, BASE_DIR)

from dotenv import load_dotenv
load_dotenv(os.path.join(BASE_DIR, ".env"))

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="PharmaIQ Command Center",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Professional Light Theme CSS ─────────────────────────────────────────────
st.markdown("""
<style>
/* ======== FONTS ======== */
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="st-"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

/* ======== MAIN BACKGROUND ======== */
.stApp {
    background: #F8FAFC;
}

/* ======== SIDEBAR ======== */
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
    background-color: transparent !important;
}

/* ======== TOP HEADER BAR ======== */
.top-bar {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 24px 32px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
}
.top-bar-icon {
    font-size: 2rem;
    line-height: 1;
}
.top-bar h1 {
    font-size: 1.5rem;
    font-weight: 800;
    color: #0F172A;
    margin: 0;
    letter-spacing: -0.025em;
}
.top-bar p {
    color: #64748B;
    margin: 2px 0 0 0;
    font-size: 0.875rem;
    font-weight: 400;
}

/* ======== METRIC CARDS ======== */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    min-height: 130px; /* Ensure enough height for labels */
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
div[data-testid="stMetric"] label, 
div[data-testid="stMetricLabel"] > div {
    color: #64748B !important;
    font-size: 0.7rem !important; /* Slightly smaller to fit better */
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    line-height: 1.2 !important;
    white-space: normal !important; /* Allow wrapping */
    word-wrap: break-word !important;
    overflow-wrap: break-word !important;
    text-overflow: clip !important; /* Remove ellipsis */
}
div[data-testid="stMetricValue"] > div {
    color: #0F172A !important;
    font-size: 1.75rem !important;
    font-weight: 800;
    margin-top: 4px;
    white-space: normal !important;
}
div[data-testid="stMetricDelta"] > div {
    font-size: 0.75rem !important;
    font-weight: 600;
    white-space: normal !important;
}

/* ======== ALERT CARDS ======== */
.card {
    border-radius: 12px;
    padding: 20px;
    margin: 12px 0;
    line-height: 1.55;
    font-size: 0.95rem;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    width: 100%;
    box-sizing: border-box;
}
.card strong {
    font-weight: 700;
    display: block;
    margin-bottom: 4px;
    font-size: 1.05rem;
}
.card p {
    margin: 0;
    color: inherit;
    white-space: normal !important;
    word-wrap: break-word !important;
}

.card-danger {
    background: #FEF2F2;
    border-left: 4px solid #EF4444;
    color: #991B1B;
}
.card-danger strong { color: #7F1D1D; }

.card-warn {
    background: #FFFBEB;
    border-left: 4px solid #F59E0B;
    color: #92400E;
}
.card-warn strong { color: #78350F; }

.card-ok {
    background: #F0FDF4;
    border-left: 4px solid #10B981;
    color: #065F46;
}
.card-ok strong { color: #064E3B; }

.card-info {
    background: #EFF6FF;
    border-left: 4px solid #3B82F6;
    color: #1E40AF;
}
.card-info strong { color: #1E3A8A; }

/* ======== SECTION HEADERS ======== */
.section-title {
    font-size: 1.125rem;
    font-weight: 700;
    color: #1E293B;
    margin: 32px 0 16px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid #E2E8F0;
    letter-spacing: -0.01em;
}

/* ======== DATAFRAMES ======== */
.stDataFrame {
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

/* ======== TABS ======== */
button[data-baseweb="tab"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 600 !important;
    color: #64748B !important;
}
button[aria-selected="true"] {
    color: #3B82F6 !important;
}

/* ======== CHAT ======== */
.stChatMessage {
    border-radius: 12px !important;
    background: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    color: #1E293B !important;
}

/* ======== SIDEBAR NAV ======== */
.nav-label {
    color: #94A3B8;
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin: 24px 0 8px 12px;
}

/* Hide Streamlit components that look technical */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ─── DB Helper ────────────────────────────────────────────────────────────────
def query_db(db_name: str, query: str, params=()) -> pd.DataFrame:
    db_path = os.path.join(DB_DIR, db_name)
    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df


# ─── Constants ────────────────────────────────────────────────────────────────
TEMP_THRESHOLD = 8.0
DISEASE_CASE_THRESHOLD = 50
TODAY = datetime.now().strftime("%Y-%m-%d")
TWO_MONTHS = (datetime.now() + timedelta(days=60)).strftime("%Y-%m-%d")


def metric_card(label, value, delta=None, delta_color="normal"):
    delta_html = ""
    if delta:
        color = "#10B981" if delta_color == "normal" else "#EF4444"
        if delta_color == "off": color = "#64748B"
        delta_html = f"<div style='color:{color}; font-size:0.8rem; font-weight:600; margin-top:4px;'>{delta}</div>"
    
    st.markdown(f"""
    <div style="
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 1px 2px 0 rgba(0,0,0,0.05);
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
    ">
        <div style="color: #64748B; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; line-height: 1.2;">{label}</div>
        <div style="color: #0F172A; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


# ─── Header Builder ──────────────────────────────────────────────────────────
def page_header(icon: str, title: str, subtitle: str):
    st.markdown(
        f"""<div class='top-bar'>
            <div class='top-bar-icon'>{icon}</div>
            <div>
                <h1>{title}</h1>
                <p>{subtitle}</p>
            </div>
        </div>""",
        unsafe_allow_html=True,
    )


def section_title(text: str):
    st.markdown(f"<div class='section-title'>{text}</div>", unsafe_allow_html=True)


# ─── Sidebar Navigation ──────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<h2 style='color:#0F172A; margin-bottom:0;'>💊 PharmaIQ</h2>", unsafe_allow_html=True)
    st.caption("Pharmaceutical Supply Chain Intelligence")
    st.divider()

    st.markdown("<div class='nav-label'>Dashboard Sections</div>", unsafe_allow_html=True)
    page = st.radio(
        "Navigate",
        [
            "🏠  Status Overview",
            "🌡️  Refrigerator Health",
            "💊  Medicine Inventory",
            "🦠  Disease Outbreaks",
            "👥  Staffing & Shifts",
            "🤖  AI Chat Assistant",
            "⚡  Run Safety Analysis",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown(
        f"""<div style='text-align:center; padding:12px; background:#F1F5F9; border-radius:8px;'>
            <span style='color:#10B981; font-size:0.75rem; font-weight:700;'>● SYSTEM OPERATIONAL</span><br/>
            <span style='color:#64748B; font-size:0.8rem;'>{TODAY}</span>
        </div>""",
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠  Status Overview":
    page_header("📊", "Supply Chain Status",
                "High-level monitoring of refrigeration, inventory, diseases, and staffing")

    # ── Fetch data ────────────────────────────────────────────────────────
    fridge_alerts = query_db("cold_chain.db", """
        SELECT c.* FROM cold_chain c
        INNER JOIN (SELECT fridge_id, MAX(timestamp) as max_ts
                    FROM cold_chain GROUP BY fridge_id) latest
        ON c.fridge_id = latest.fridge_id AND c.timestamp = latest.max_ts
        WHERE c.temperature_celsius > ? OR c.temperature_celsius < 0
    """, (TEMP_THRESHOLD,))

    low_stock = query_db("inventory_sales.db",
        "SELECT * FROM inventory_sales WHERE units_in_stock < reorder_level")

    expiring = query_db("inventory_sales.db",
        "SELECT * FROM inventory_sales WHERE expiry_date <= ? AND expiry_date >= ?",
        (TWO_MONTHS, TODAY))

    disease_spikes = query_db("epidemiological.db",
        "SELECT * FROM epidemiological WHERE cases_reported > ?",
        (DISEASE_CASE_THRESHOLD,))

    absent = query_db("hr_scheduling.db",
        "SELECT * FROM hr_scheduling WHERE present = 'FALSE'")

    # ── Metric cards ──────────────────────────────────────────────────────
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        metric_card("Refrigerator Alerts", f"{len(fridge_alerts)}",
                    delta=f"{len(fridge_alerts)} fridges at risk" if len(fridge_alerts) else "All Stable",
                    delta_color="inverse" if len(fridge_alerts) else "off")
    with c2:
        metric_card("Critical Low Stock", f"{len(low_stock)}",
                    delta=f"{len(low_stock)} items need restock" if len(low_stock) else "Stock Healthy",
                    delta_color="inverse" if len(low_stock) else "off")
    with c3:
        metric_card("Medicines Expiring Soon", f"{len(expiring)}",
                    delta="Action Required" if len(expiring) else "No Expiries",
                    delta_color="inverse" if len(expiring) else "off")
    with c4:
        metric_card("Disease Spikes Observed", f"{len(disease_spikes)}",
                    delta=f"Monitoring {len(disease_spikes)} districts" if len(disease_spikes) else "Stable",
                    delta_color="inverse" if len(disease_spikes) else "off")
    with c5:
        metric_card("Staffing Absence Alerts", f"{len(absent)}",
                    delta=f"{len(absent)} staff missing" if len(absent) else "Optimal Coverage",
                    delta_color="inverse" if len(absent) else "off")

    # ── Urgent Recommendations ────────────────────────────────────────────
    section_title("⚠️ Priority Actions & Alerts")

    has_urgent = False

    # Critical fridge temps
    if len(fridge_alerts) > 0:
        critical_fridges = fridge_alerts[fridge_alerts["temperature_celsius"] > 15]
        for _, row in critical_fridges.iterrows():
            has_urgent = True
            st.markdown(
                f"""<div class='card card-danger'>
                <strong>🔴 URGENT: Refrigerator {row['fridge_id']} is too hot ({row['temperature_celsius']}°C)</strong>
                <p>The temperature is dangerously high. Vaccines and temperature-sensitive medicines in Batch {row['batch_id']} are at immediate risk of losing effectiveness. Please move them to a functioning unit immediately.</p>
                </div>""", unsafe_allow_html=True)

        frozen = fridge_alerts[fridge_alerts["temperature_celsius"] < 0]
        for _, row in frozen.iterrows():
            has_urgent = True
            st.markdown(
                f"""<div class='card card-danger'>
                <strong>🧊 ALERT: Refrigerator {row['fridge_id']} is freezing ({row['temperature_celsius']}°C)</strong>
                <p>Freezing has been detected. This can destroy insulin and many liquid medications. Ensure the unit is not set too low and inspect the medicines in Batch {row['batch_id']} for damage.</p>
                </div>""", unsafe_allow_html=True)

    # Out of stock
    zero_stock = low_stock[low_stock["units_in_stock"] == 0] if len(low_stock) > 0 else pd.DataFrame()
    for _, row in zero_stock.iterrows():
        has_urgent = True
        name = row['sku'].replace('SKU-', '').replace('-', ' ').title()
        st.markdown(
            f"""<div class='card card-danger'>
            <strong>🚫 OUT OF STOCK: {name} at {row['store_id']}</strong>
            <p>Our records show zero units of {name} remaining at this location. Restock is required immediately to avoid turning away patients. Recommended order: {int(row['reorder_level'])} units.</p>
            </div>""", unsafe_allow_html=True)

    # Major outbreaks
    if len(disease_spikes) > 0:
        major = disease_spikes[disease_spikes["cases_reported"] > 200]
        for _, row in major.iterrows():
            has_urgent = True
            st.markdown(
                f"""<div class='card card-warn'>
                <strong>🦠 OUTBREAK: High {row['disease_name']} numbers in {row['district_id']}</strong>
                <p>There are {int(row['cases_reported'])} cases reported today, which is significantly above normal. Please ensure that stores in this district have enough support medication (rehydration salts, fever reducers, etc.) in stock.</p>
                </div>""", unsafe_allow_html=True)

    if not has_urgent:
        st.markdown(
            """<div class='card card-ok'>
            <strong>✅ No Urgent Actions Needed</strong>
            <p>All critical indicators are currently within safe ranges.</p>
            </div>""", unsafe_allow_html=True)

    # ── Quick Summary Tables ──────────────────────────────────────────────
    st.markdown("")
    col_a, col_b = st.columns(2)

    with col_a:
        section_title("🌡️ Refrigerator Status")
        latest_readings = query_db("cold_chain.db", """
            SELECT c.fridge_id AS "Unit ID", c.temperature_celsius AS "Temp",
                   c.humidity_percent AS "Humidity", c.batch_id AS "Stored Batch",
                   c.timestamp AS "Last Check"
            FROM cold_chain c
            INNER JOIN (SELECT fridge_id, MAX(timestamp) as max_ts
                        FROM cold_chain GROUP BY fridge_id) latest
            ON c.fridge_id = latest.fridge_id AND c.timestamp = latest.max_ts
            ORDER BY c.temperature_celsius DESC
        """)
        st.dataframe(latest_readings, use_container_width=True, hide_index=True)

    with col_b:
        section_title("💊 Stock to Reorder")
        if len(low_stock) > 0:
            display_stock = low_stock.copy()
            display_stock["Item Name"] = display_stock["sku"].str.replace("SKU-", "").str.replace("-", " ").str.title()
            st.dataframe(
                display_stock[["store_id", "Item Name", "units_in_stock", "reorder_level"]].rename(columns={
                    "store_id": "Store", "units_in_stock": "Current Stock", "reorder_level": "Restock Target"
                }),
                use_container_width=True, hide_index=True)
        else:
            st.info("All medicine levels are adequate.")


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: REFRIGERATOR HEALTH
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🌡️  Refrigerator Health":
    page_header("🌡️", "Refrigerator Monitoring",
                "Detailed temperature and humidity tracking for cold-storage units")

    latest = query_db("cold_chain.db", """
        SELECT c.fridge_id AS "Unit", c.temperature_celsius AS "Temperature (°C)",
               c.humidity_percent AS "Humidity (%)", c.batch_id AS "Batch Info",
               c.alert_flag AS "Warning", c.timestamp AS "Time of Reading"
        FROM cold_chain c
        INNER JOIN (SELECT fridge_id, MAX(timestamp) as max_ts
                    FROM cold_chain GROUP BY fridge_id) latest
        ON c.fridge_id = latest.fridge_id AND c.timestamp = latest.max_ts
        ORDER BY c.temperature_celsius DESC
    """)

    alerts = latest[(latest["Temperature (°C)"] > TEMP_THRESHOLD) | (latest["Temperature (°C)"] < 0)]

    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Units Monitored", len(latest))
    with c2: metric_card("Active Temp Breaches", len(alerts), delta_color="inverse" if len(alerts) else "off")
    with c3:
        avg_temp = latest["Temperature (°C)"].mean()
        metric_card("System Average Temp", f"{avg_temp:.1f}°C")

    if len(alerts) > 0:
        section_title("Units requiring inspection")
        for _, row in alerts.iterrows():
            temp = row["Temperature (°C)"]
            if temp > 15 or temp < 0:
                css = "card-danger"
                msg = "CRITICAL FAILURE"
            else:
                css = "card-warn"
                msg = "Temperature High"
            st.markdown(
                f"""<div class='card {css}'>
                <strong>{row['Unit']} — {msg}</strong>
                <p>The unit is currently at <strong>{temp}°C</strong>. Stable temperature should be between 2°C and 8°C. This unit is storing <strong>{row['Batch Info']}</strong>. Please verify the power supply and seal.</p>
                </div>""", unsafe_allow_html=True)

    section_title("All Unit Readings")
    st.dataframe(latest, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: MEDICINE INVENTORY
# ══════════════════════════════════════════════════════════════════════════════
elif page == "💊  Medicine Inventory":
    page_header("💊", "Medicine Supply Management",
                "Monitoring stock quantities, reorder points, and approaching expiry dates")

    all_inv = query_db("inventory_sales.db", "SELECT * FROM inventory_sales")
    low_stock = query_db("inventory_sales.db",
        "SELECT * FROM inventory_sales WHERE units_in_stock < reorder_level ORDER BY units_in_stock ASC")
    expiring = query_db("inventory_sales.db",
        "SELECT * FROM inventory_sales WHERE expiry_date <= ? AND expiry_date >= ? ORDER BY expiry_date ASC",
        (TWO_MONTHS, TODAY))

    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Total Medications", len(all_inv))
    with c2: metric_card("Stock to Reorder", len(low_stock), delta_color="inverse" if len(low_stock) else "off")
    with c3: metric_card("Expiring Soon (60d)", len(expiring), delta_color="inverse" if len(expiring) else "off")

    st.markdown("")
    tab1, tab2, tab3 = st.tabs(["📦 Stock Alerts", "📅 Expiring Soon", "📋 All Medicines"])

    with tab1:
        if len(low_stock) > 0:
            for _, row in low_stock.iterrows():
                name = row["sku"].replace("SKU-", "").replace("-", " ").title()
                if row["units_in_stock"] == 0:
                    css, status = "card-danger", "OUT OF STOCK"
                elif row["units_in_stock"] <= 5:
                    css, status = "card-danger", "REPLENISH URGENTLY"
                else:
                    css, status = "card-warn", "STOCK LEVEL LOW"
                st.markdown(
                    f"""<div class='card {css}'>
                    <strong>{name} ({row['store_id']}) — {status}</strong>
                    <p>Current stock: <strong>{int(row['units_in_stock'])} units</strong>. Restoration point: {int(row['reorder_level'])} units. Please place an order for more stock immediately.</p>
                    </div>""", unsafe_allow_html=True)
        else:
            st.success("All medications have sufficient stock.")

    with tab2:
        if len(expiring) > 0:
            st.markdown(f"<p style='color:#64748B;'>The following {len(expiring)} items will expire soon. Consider prioritizing sales or returning to supplier.</p>", unsafe_allow_html=True)
            exp_display = expiring.copy()
            exp_display["Item"] = exp_display["sku"].str.replace("SKU-", "").str.replace("-", " ").str.title()
            st.dataframe(
                exp_display[["store_id", "Item", "units_in_stock", "expiry_date"]].rename(columns={
                    "store_id": "Store", "units_in_stock": "In Stock", "expiry_date": "Expiry Date"
                }),
                use_container_width=True, hide_index=True)
        else:
            st.success("No medications are expiring in the next 60 days.")

    with tab3:
        inv_display = all_inv.copy()
        inv_display["Medicine"] = inv_display["sku"].str.replace("SKU-", "").str.replace("-", " ").str.title()
        st.dataframe(
            inv_display[["store_id", "Medicine", "units_in_stock", "reorder_level", "expiry_date", "price_per_unit"]].rename(columns={
                "store_id": "Store Location", "units_in_stock": "Quantity", "reorder_level": "Min. Required", "expiry_date": "Expiry Date", "price_per_unit": "Price (₹)"
            }),
            use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: DISEASE OUTBREAKS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🦠  Disease Outbreaks":
    page_header("🦠", "Disease Surveillance",
                "Monitoring geographical case spikes to anticipate medicine demand")

    all_epi = query_db("epidemiological.db",
        "SELECT * FROM epidemiological ORDER BY report_date DESC, cases_reported DESC")
    spikes = query_db("epidemiological.db",
        "SELECT * FROM epidemiological WHERE cases_reported > ? ORDER BY cases_reported DESC",
        (DISEASE_CASE_THRESHOLD,))

    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Monitoring Districts", all_epi["district_id"].nunique())
    with c2: metric_card("Active Spikes Found", len(spikes), delta_color="inverse" if len(spikes) else "off")
    with c3:
        top_disease = all_epi.iloc[0]["disease_name"] if not all_epi.empty else "None"
        metric_card("Most Active Disease", top_disease)

    if len(spikes) > 0:
        section_title("District Alert Levels")
        for _, row in spikes.iterrows():
            cases = int(row["cases_reported"])
            if cases > 200:
                css, alert_name = "card-danger", "CRITICAL SPIKE"
            elif cases > 100:
                css, alert_name = "card-warn", "WARNING LEVEL"
            else:
                css, alert_name = "card-info", "ABOVE AVERAGE"
            st.markdown(
                f"""<div class='card {css}'>
                <strong>{row['disease_name']} in {row['district_id']} — {alert_name}</strong>
                <p>There have been <strong>{cases:,} cases</strong> reported on {row['report_date']}. Stores in this area should prepare for increased demand for related treatments.</p>
                </div>""", unsafe_allow_html=True)

    section_title("Recent Epidemiological Data")
    st.dataframe(
        all_epi.rename(columns={
            "district_id": "District", "report_date": "Date", "disease_name": "Disease", "cases_reported": "Cases", "report_source": "Source"
        }),
        use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: STAFFING & SHIFTS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "👥  Staffing & Shifts":
    page_header("👥", "Staffing & Scheduling",
                "Ensuring store coverage and adherence to workload regulations")

    all_hr = query_db("hr_scheduling.db", "SELECT * FROM hr_scheduling ORDER BY shift_date DESC")
    absent = query_db("hr_scheduling.db", "SELECT * FROM hr_scheduling WHERE present = 'FALSE'")
    overtime = query_db("hr_scheduling.db",
        "SELECT * FROM hr_scheduling WHERE CAST(shift_hours AS REAL) > 10 AND present = 'TRUE'")

    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Shifts Scheduled", len(all_hr))
    with c2: metric_card("Absences Observed Today", len(absent), delta_color="inverse" if len(absent) else "off")
    with c3: metric_card("Overtime Flags", len(overtime), delta_color="inverse" if len(overtime) else "off")

    tab1, tab2, tab3 = st.tabs(["❌ Absences", "⏰ Overtime Flags", "📋 Schedule Log"])

    with tab1:
        if len(absent) > 0:
            for _, row in absent.iterrows():
                st.markdown(
                    f"""<div class='card card-danger'>
                    <strong>Staff Absent: {row['pharmacist_id']}</strong>
                    <p>The pharmacist was scheduled for the <strong>{row['shift_type']}</strong> shift at <strong>{row['store_id']}</strong> today ({row['shift_date']}) but has not reported for duty. coverage may be required.</p>
                    </div>""", unsafe_allow_html=True)
        else:
            st.success("All staff are present and accounted for.")

    with tab2:
        if len(overtime) > 0:
            for _, row in overtime.iterrows():
                st.markdown(
                    f"""<div class='card card-warn'>
                    <strong>Staff Overworked: {row['pharmacist_id']}</strong>
                    <p>This pharmacist has worked <strong>{row['shift_hours']} hours</strong> at {row['store_id']}. This exceeds the 10-hour safety limit. Fatigue may lead to errors; please adjust tomorrow's schedule.</p>
                    </div>""", unsafe_allow_html=True)
        else:
            st.success("No shifts exceed the safety hour limit.")

    with tab3:
        st.dataframe(
            all_hr.rename(columns={
                "store_id": "Store", "pharmacist_id": "Pharmacist ID", "shift_date": "Date", "shift_type": "Shift", "shift_hours": "Hours"
            })[["Store", "Pharmacist ID", "Date", "Shift", "Present", "Hours"]],
            use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: AI ASSISTANT
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🤖  AI Chat Assistant":
    page_header("🤖", "Ask the AI Assistant",
                "Talk to PharmaIQ in plain language about your inventory, fridges, or trends")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant",
             "content": ("👋 Welcome! I'm your AI Pharma assistant.\n\n"
                         "How can I help you today? You can ask me simple questions like:\n"
                         "- *\"Which fridges are too hot right now?\"*\n"
                         "- *\"Which medicines are out of stock at Store 001?\"*\n"
                         "- *\"Are there any disease outbreaks I should know about?\"*")}
        ]

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if user_input := st.chat_input("Ask a question about your pharmacy operations…"):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        # Build DB context
        all_inventory = query_db("inventory_sales.db", "SELECT * FROM inventory_sales")
        all_cold = query_db("cold_chain.db", "SELECT * FROM cold_chain")
        all_epi = query_db("epidemiological.db", "SELECT * FROM epidemiological")
        all_hr = query_db("hr_scheduling.db", "SELECT * FROM hr_scheduling")

        from src.orchestrator.prompts import CHATBOT_SYSTEM_PROMPT
        context_str = f"{CHATBOT_SYSTEM_PROMPT}\nToday is {TODAY}.\n\n"
        context_str += f"=== MEDICINE LEVELS ===\n{all_inventory.to_string(index=False)}\n\n"
        context_str += f"=== REFRIGERATOR TEMPERATURES ===\n{all_cold.to_string(index=False)}\n\n"
        context_str += f"=== DISEASE REPORTS ===\n{all_epi.to_string(index=False)}\n\n"
        context_str += f"=== STAFF SCHEDULES ===\n{all_hr.to_string(index=False)}"

        with st.chat_message("assistant"):
            with st.spinner("Analyzing…"):
                try:
                    import google.generativeai as genai
                    genai.configure(api_key=os.environ.get("GOOGLE_API_KEY", ""))
                    model = genai.GenerativeModel("gemini-2.0-flash")
                    response = model.generate_content(f"{context}\n\nUser Question: {user_input}")
                    reply = response.text
                except Exception as e:
                    reply = "I'm having trouble connecting to my brain right now. Please try again in a moment."

                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE: RUN AI ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "⚡  Run Safety Analysis":
    page_header("⚡", "Deep Safety Analysis",
                "Execute the 8-Layer AI pipeline to detect hidden risks and safety concerns")

    st.markdown("""
    This process activates multiple specialized AI agents that:
    1.  **Safety Scan**: Check all temperature sensors and inventory logs.
    2.  **Correlate**: Link disease outbreaks to stock needs.
    3.  **Validate**: Peer-review recommendations for medical safety.
    """)

    if st.button("🚀 Begin Full Analysis", type="primary"):
        with st.spinner("Coordinating AI agents…"):
            try:
                from src.orchestrator.graph import create_pharma_graph
                graph = create_pharma_graph()
                initial_state = {
                    "plans": [], "actions": [], "critiques": [],
                    "status": "pending", "raw_data": {}, "errors": [],
                }
                result = graph.invoke(initial_state)

                st.markdown("<div class='card card-ok'><strong>✅ Analysis Engine Completed</strong></div>", unsafe_allow_html=True)

                section_title("Summary of Findings")
                for plan in result.get("plans", []):
                    st.info(plan)

                section_title("Agent Recommendations")
                for action in result.get("actions", []):
                    st.json(action)

                section_title("Safety Reviewer Output")
                for critique in result.get("critiques", []):
                    st.warning(critique)

                section_title("Approval Decision")
                status = result.get("status", "unknown")
                if status == "approved":
                    st.success("✅ AUTO-APPROVED: All actions are confirmed safe and have been triggered.")
                else:
                    st.warning("⚠️ ESCALATED: Potential safety or compliance risks detected. Manual review recommended.")

            except Exception as e:
                st.error(f"The analysis failed: {str(e)}")
