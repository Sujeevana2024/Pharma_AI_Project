import sqlite3
import csv
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCHEMA_DIR = os.path.join(BASE_DIR, 'data/schemas')
DB_DIR = os.path.join(BASE_DIR, 'src/db')

def init_db(db_name, csv_name, schema_sql):
    db_path = os.path.join(DB_DIR, db_name)
    csv_path = os.path.join(SCHEMA_DIR, csv_name)
    
    print(f"Initializing {db_name} from {csv_name}...")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create table
    cursor.execute(schema_sql)
    
    # Clear old data for clean re-init
    table_name = db_name.split('.')[0]
    cursor.execute(f"DELETE FROM {table_name}")
    
    # Ingest CSV
    with open(csv_path, mode='r') as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        placeholders = ', '.join(['?'] * len(columns))
        query = f"INSERT INTO {db_name.split('.')[0]} ({', '.join(columns)}) VALUES ({placeholders})"
        
        for row in reader:
            cursor.execute(query, [v for v in row.values()])
    
    conn.commit()
    conn.close()
    print(f"Successfully initialized {db_name}")

def run():
    # 1. Cold Chain
    init_db('cold_chain.db', 'cold_chain.csv', '''
        CREATE TABLE IF NOT EXISTS cold_chain (
            fridge_id TEXT,
            timestamp TEXT,
            temperature_celsius REAL,
            humidity_percent REAL,
            batch_id TEXT,
            alert_flag TEXT
        )
    ''')

    # 2. Epidemiological
    init_db('epidemiological.db', 'epidemiological.csv', '''
        CREATE TABLE IF NOT EXISTS epidemiological (
            district_id TEXT,
            report_date TEXT,
            disease_name TEXT,
            cases_reported INTEGER,
            report_source TEXT
        )
    ''')

    # 3. Inventory
    init_db('inventory_sales.db', 'inventory_sales.csv', '''
        CREATE TABLE IF NOT EXISTS inventory_sales (
            store_id TEXT,
            sku TEXT,
            date TEXT,
            units_sold INTEGER,
            units_in_stock INTEGER,
            expiry_date TEXT,
            reorder_level INTEGER,
            price_per_unit REAL
        )
    ''')

    # 4. HR & Scheduling
    init_db('hr_scheduling.db', 'hr_scheduling.csv', '''
        CREATE TABLE IF NOT EXISTS hr_scheduling (
            store_id TEXT,
            pharmacist_id TEXT,
            shift_date TEXT,
            shift_type TEXT,
            scheduled TEXT,
            present TEXT,
            shift_hours REAL,
            compliance_flag TEXT
        )
    ''')

if __name__ == "__main__":
    run()
