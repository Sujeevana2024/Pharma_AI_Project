import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_DIR = os.path.join(BASE_DIR, 'src/db')

def verify(db_name, table_name):
    db_path = os.path.join(DB_DIR, db_name)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]
    conn.close()
    print(f"Table {table_name} in {db_name} has {count} entries.")

if __name__ == "__main__":
    verify('cold_chain.db', 'cold_chain')
    verify('epidemiological.db', 'epidemiological')
    verify('inventory_sales.db', 'inventory_sales')
    verify('hr_scheduling.db', 'hr_scheduling')
