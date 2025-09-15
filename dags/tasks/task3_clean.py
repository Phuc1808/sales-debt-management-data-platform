import psycopg2

def clean_func(**kwargs):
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
        DROP TABLE IF EXISTS staging.sales_debt_clean;
        CREATE TABLE staging.sales_debt_clean AS
        WITH tb1 AS (
            SELECT
                transaction_id,
                transaction_date,
                customer_id,
                COALESCE(product_category,'consumption') AS product_category,
                COALESCE(sales_amount,0) AS sales_amount,
                COALESCE(debt_amount,0) AS debt_amount,
                COALESCE(currency,'USD') AS currency,
                ROW_NUMBER() OVER (PARTITION BY customer_id)
            FROM staging.sales_debt_extracted 
        )
        SELECT *
        FROM tb1
        """
    )
    conn.commit()


    cur.close()
    conn.close()

    print("Done")

if __name__ == "__main__":
    clean_func()