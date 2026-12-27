import duckdb

BRONZE = """
CREATE OR REPLACE TABLE bronze_orders AS
SELECT * FROM read_csv('data/raw/*.csv', header = true, all_varchar = true, filename = true)
"""

SILVER = """
CREATE OR REPLACE TABLE silver_orders AS
SELECT
    CAST(order_id AS INTEGER)            AS order_id,
    CAST(order_date AS DATE)             AS order_date,
    product,
    CAST(quantity AS INTEGER)            AS quantity,
    CAST(unit_price AS DECIMAL(10, 2))   AS unit_price,
    filename                             AS source_file
FROM bronze_orders
"""

GOLD = """
CREATE OR REPLACE TABLE gold_daily_revenue AS
SELECT
    order_date,
    COUNT(*)              AS orders,
    product,
    SUM(quantity * unit_price) AS revenue
FROM silver_orders
GROUP BY order_date, product
"""


def main():
    with duckdb.connect("data/warehouse.duckdb") as conn:
        for name, sql in [("bronze", BRONZE), ("silver", SILVER), ("gold", GOLD)]:
            print(f"Eseguo {name}...")
            conn.execute(sql)
        conn.sql("SELECT * FROM gold_daily_revenue ORDER BY order_date").show()


if __name__ == "__main__":
    main()