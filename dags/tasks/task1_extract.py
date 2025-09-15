import pandas as pd
import os
import csv

raw_dir = "/opt/airflow/data/raw"
processed_dir = "/opt/airflow/data/processed"

form_df = ["transaction_id","transaction_date","customer_id","product_category", "sales_amount", "debt_amount","currency"]
mapping_cols = {
    "Transaction ID": "transaction_id",
    "Date": "transaction_date",
    "DueDate": "transaction_date",
    "Customer ID": "customer_id",
    "Customer": "customer_id",
    "Product Category": "product_category",
    "Total Amount": "sales_amount",
    "Amount": "debt_amount",
    "Currency": "currency"
}

def extract_func(**kwargs):
    files = ["sales.csv","debt.csv"]
    all_dt = []
    for f in files:
        now_path = os.path.join(raw_dir,f)
        with open(now_path,"r") as infile :
            dt = pd.read_csv(now_path)
            cols = list(dt.columns)

            df = pd.DataFrame(dt,columns=cols)
            df = df.rename(columns=mapping_cols)
            for col in form_df:
                if col not in df.columns:
                    df[col] = None

            df = df[form_df]
            all_dt.append(df)
        
    final_df = pd.concat(all_dt,ignore_index= True)

    os.makedirs(processed_dir,exist_ok= True)
    final_path = os.path.join(processed_dir,"sales_debt_extracted.csv")
    final_df.to_csv(final_path,index= False)

    print("Done")
    print("Saved to", final_path)
if __name__ == "__main__":
    extract_func()