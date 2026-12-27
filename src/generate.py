import csv
import random
from datetime import date, timedelta
from pathlib import Path

RAW_DIR = Path("data/raw")

# (prodotto, categoria, prezzo, popolarità, quantità massima per ordine)
PRODUCTS = [
    ("Laptop 14 pollici 16GB", "Computer", 899.00, 6, 2),
    ("Laptop 16 pollici 32GB", "Computer", 1449.00, 3, 1),
    ("Mini PC", "Computer", 479.00, 3, 2),
    ("Monitor 24 pollici Full HD", "Monitor", 129.90, 8, 3),
    ("Monitor 27 pollici 4K", "Monitor", 319.00, 5, 2),
    ("Tastiera meccanica", "Accessori", 89.90, 10, 3),
    ("Mouse wireless", "Accessori", 29.90, 18, 5),
    ("Webcam Full HD", "Accessori", 59.90, 7, 3),
    ("Hub USB-C 7 porte", "Accessori", 39.90, 12, 4),
    ("Cavo HDMI 2 m", "Accessori", 9.90, 20, 6),
    ("Cuffie Bluetooth", "Audio", 79.90, 11, 2),
    ("Cuffie con cancellazione rumore", "Audio", 249.00, 5, 1),
    ("SSD esterno 1TB", "Archiviazione", 99.90, 9, 3),
    ("Chiavetta USB 128GB", "Archiviazione", 14.90, 15, 6),
    ("Sedia ergonomica", "Arredo ufficio", 229.00, 4, 2),
    ("Scrivania regolabile", "Arredo ufficio", 389.00, 2, 1),
]
WEIGHTS = [product[3] for product in PRODUCTS]


def main():
    random.seed(42)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    order_id = 1
    for day in range(7):
        order_date = date(2026, 12, 1) + timedelta(days=day)
        with open(RAW_DIR / f"orders_{order_date}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["order_id", "order_date", "product", "category", "quantity", "unit_price"])
            for _ in range(random.randint(80, 140)):
                name, category, price, _, max_quantity = random.choices(PRODUCTS, weights=WEIGHTS)[0]
                writer.writerow([order_id, order_date, name, category, random.randint(1, max_quantity), price])
                order_id += 1


if __name__ == "__main__":
    main()