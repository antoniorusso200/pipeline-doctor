import sys

import duckdb

RECONCILIATION = """
SELECT d.total AS daily_total, p.total AS product_total
FROM (SELECT SUM(revenue) AS total FROM gold_daily_revenue) AS d,
     (SELECT SUM(revenue) AS total FROM gold_product_revenue) AS p
WHERE d.total IS DISTINCT FROM p.total
"""

DUPLICATE_ORDERS = """
SELECT
    order_id,
    COUNT(*)                    AS occurrences,
    LIST(DISTINCT source_file)  AS source_files
FROM silver_orders
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY order_id
"""

CHECKS = [
    ("riconciliazione", RECONCILIATION),
    ("ordini_duplicati", DUPLICATE_ORDERS),
]


def main():
    failed = 0
    with duckdb.connect("data/warehouse.duckdb", read_only=True) as conn:
        for name, sql in CHECKS:
            rows = conn.execute(sql).fetchall()
            if rows:
                failed += 1
                print(f"❌ {name}: {len(rows)} problemi, esempio: {rows[0]}")
            else:
                print(f"✅ {name}")

    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()