import sqlite3
import os
from langchain.tools import tool

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_DIR = os.path.join(BASE_DIR, 'src/db')

def query_db(db_name, query, params=()):
    db_path = os.path.join(DB_DIR, db_name)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@tool
def check_cold_chain_alerts():
    """Queries the Cold Chain database for any batch alerts (alert_flag TRUE)."""
    return query_db('cold_chain.db', "SELECT * FROM cold_chain WHERE alert_flag = 'TRUE'")

@tool
def get_epidemiological_trends():
    """Retrieves all public health reports to identify disease spikes."""
    return query_db('epidemiological.db', "SELECT * FROM epidemiological ORDER BY report_date DESC")

@tool
def check_inventory_levels():
    """Identifies SKU items that are below their reorder levels or near expiry."""
    return query_db('inventory_sales.db', "SELECT * FROM inventory_sales WHERE units_in_stock < reorder_level")

@tool
def get_hr_compliance_issues():
    """Lists any staffing shifts that have compliance_flag set to FALSE."""
    return query_db('hr_scheduling.db', "SELECT * FROM hr_scheduling WHERE compliance_flag = 'FALSE'")

# List of all tools for agent consumption
PHARMA_TOOLS = [
    check_cold_chain_alerts,
    get_epidemiological_trends,
    check_inventory_levels,
    get_hr_compliance_issues
]
