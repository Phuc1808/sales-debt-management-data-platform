import psycopg2

def insert_func(**kwargs):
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
    CREATE SCHEMA IF NOT EXISTS mart
    """
    )
    conn.commit()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS mart.dim_customer (
            customer_id VARCHAR PRIMARY KEY
        )
        """
    )
    conn.commit()

    cur.execute(
        """
        INSERT INTO mart.dim_customer (customer_id)
        SELECT  DISTINCT customer_id
        FROM staging.sales_debt_clean
        WHERE customer_id IS NOT NULL
        ON CONFLICT (customer_id) DO NOTHING
        """
    )
    conn.commit()


    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS mart.fact_sales_debt (
            id SERIAL PRIMARY KEY,
            transaction_id VARCHAR,
            transaction_date TIMESTAMP,
            customer_id VARCHAR REFERENCES mart.dim_customer(customer_id),
            product_category VARCHAR,
            sales_amount NUMERIC,
            debt_amount NUMERIC,
            currency VARCHAR
        )
        """
    )
    conn.commit()

    cur.execute(
        """
        INSERT INTO mart.fact_sales_debt (
            transaction_id,
            transaction_date,
            customer_id,
            product_category,
            sales_amount,
            debt_amount,
            currency
        )
        SELECT 
            transaction_id,
            transaction_date,
            customer_id,
            product_category,
            sales_amount,
            debt_amount,
            currency
        FROM staging.sales_debt_clean
        """
    )
    conn.commit()

    cur.close()
    conn.close()

    print("Done")

if __name__ == "__main__":
    insert_func()