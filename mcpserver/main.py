import sqlite3
import logging
from fastmcp import FastMCP

# Inisialisasi FastMCP
mcp = FastMCP("PricingAgentUMKM")
DB_NAME = "umkm_data.db"

def init_db():
    """Membuat skema database dan memasukkan sample data (Bahan Baku & Overhead)."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS ingredients
                      (name TEXT PRIMARY KEY, cost_per_unit REAL, unit TEXT)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS benchmarks
                      (product_type TEXT, location TEXT, average_price REAL)''')

    # Sample Data: Harga bahan dan overhead tersembunyi
    ingredients_data = [
        ('Ayam', 40.0, 'gram'),          # Rp 40.000 / kg
        ('Beras', 15.0, 'gram'),         # Rp 15.000 / kg
        ('Cabai', 60.0, 'gram'),         # Rp 60.000 / kg
        ('Bawang', 35.0, 'gram'),        # Rp 35.000 / kg
        ('Bumbu Rahasia', 500.0, 'porsi'),
        ('Kemasan Box', 1500.0, 'pcs'),  # Overhead
        ('Gas & Listrik', 800.0, 'porsi') # Overhead
    ]
    
    # Sample Data: Harga kompetitor
    benchmarks_data = [
        ('Nasi Ayam Sambal Matah', 'Surabaya', 22000.0),
        ('Nasi Ayam Geprek', 'Surabaya', 18000.0)
    ]

    cursor.executemany('INSERT OR IGNORE INTO ingredients VALUES (?, ?, ?)', ingredients_data)
    cursor.executemany('INSERT OR IGNORE INTO benchmarks VALUES (?, ?, ?)', benchmarks_data)
    conn.commit()
    conn.close()

@mcp.tool()
def calculate_hpp(ingredients_list: dict[str, float]) -> dict:
    """
    Menghitung total HPP berdasarkan daftar bahan baku dan kuantitasnya.
    Format input: {"Ayam": 150, "Beras": 100, "Kemasan Box": 1, "Gas & Listrik": 1}
    """
    print(f"DEBUG: Menghitung HPP untuk {ingredients_list}")
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        names = list(ingredients_list.keys())
        if not names:
             return {"status": "error", "message": "Daftar bahan kosong."}

        # Batch query untuk menghindari N+1 problem
        placeholders = ','.join(['?'] * len(names))
        query = f"SELECT name, cost_per_unit FROM ingredients WHERE name IN ({placeholders})"
        cursor.execute(query, names)
        db_results = cursor.fetchall()

    costs = {name: cost for name, cost in db_results}
    
    total_hpp = 0.0
    details = {}

    for item, qty in ingredients_list.items():
        if item in costs:
            item_cost = costs[item] * qty
            total_hpp += item_cost
            details[item] = {"qty": qty, "cost": item_cost}
        else:
            details[item] = {"qty": qty, "cost": 0, "error": "Bahan tidak ditemukan"}

    return {
        "status": "success",
        "total_hpp": total_hpp,
        "rincian_biaya": details
    }

@mcp.tool()
def get_market_benchmark(product_type: str, location: str = "Surabaya") -> dict:
    """Mengambil data harga rata-rata kompetitor sejenis di area terdekat."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT average_price FROM benchmarks WHERE product_type = ? AND location = ?", 
                       (product_type, location))
        result = cursor.fetchone()

    if result:
        return {"product_type": product_type, "location": location, "average_price": result[0]}
    return {"status": "error", "message": f"Data benchmark untuk {product_type} di {location} tidak ditemukan."}

if __name__ == "__main__":
    init_db()
    print("Database SQLite terinisialisasi. Menjalankan FastMCP Server...")
    mcp.run(transport="http", host="127.0.0.1", port=9000)