import pandas as pd
import psycopg2

def load_staging_func(**kwargs):
    file_path = "/opt/airflow/data/processed/sales_debt_extracted.csv"
    df = pd.read_csv(file_path)

    conn = psycopg2.connect(
        host="postgres",
        database="finance_db",
        user="postgres",
        password="18082005",
        port=5432
    )

    cur = conn.cursor()

    cur.execute(
        """
        CREATE SCHEMA IF NOT EXISTS staging
        """
    )
    conn.commit()

    cur.execute(
        """
        DROP TABLE IF EXISTS staging.sales_debt_extracted
        """
    )
    conn.commit()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS staging.sales_debt_extracted (
            transaction_id VARCHAR,
            transaction_date TIMESTAMP,
            customer_id VARCHAR,
            product_category VARCHAR,
            sales_amount NUMERIC,
            debt_amount NUMERIC,
            currency VARCHAR
        )
        """
    )
    conn.commit()


    for ind, row in df.iterrows():
        cur.execute("""
            INSERT INTO staging.sales_debt_extracted (transaction_id,transaction_date,customer_id,product_category,sales_amount,debt_amount,currency)
            VALUES (%s, %s, %s, %s, %s, %s, %s);
        """, (row["transaction_id"], row["transaction_date"], row["customer_id"], row["product_category"], row["sales_amount"], row["debt_amount"], row["currency"]))
    conn.commit()


    cur.close()
    conn.close()

    print("Done")

if __name__ == "__main__":
    load_staging_func()