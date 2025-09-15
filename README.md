Project : Sales & Debt Data Warehouse Data Platform 
 
Overview :  
 
Dự án này xây dựng một Data Platform để quản lí dữ liệu bán hàng (sales) và công nợ 
(debt). 
Pipeline bao gồm :  
+ Thu thập dữ liệu từ các file CSV. 
+ Nạp dữ liệu vào PostgreSQL Data Warehouse với các schema chuẩn 
(raw,staging,mart). 
+ Làm sạch , chuẩn hóa và mô hình hóa dữ liệu thành bảng dim và fact. 
+ Orchestrated bằng Apache Airflow và triển khai bằng Docker Compose. 
+ Trực quan hóa dữ liệu bằng Streamlit. 
 
Architecture :  
 
                CSV files (sales.csv, debt.csv) 
                            | 
                            v 
                     Extract (Python) 
                            | 
                            v 
                        Load → raw 
                            | 
                            v 
                Transform & Clean → staging 
                            | 
                            v 
                Data Modeling (dim/fact) → mart 
                            | 
                            v 
                        Streamlit 
 
 
Tech Stack :  
+ Python (pandas,psycopg2,SQLAlchemy) 
+ PostgreSQL (schema) 
+ Apache Airflow (task orchestration, DAG scheduling)  
+ Docker Compose (containerization)  
+ Streamlit (dashboard) 

Project Structure :
Sales_&_Debt_Management_Data_Platform/
├── dags/                      
│   ├── dag_workflow.py    
│   └── tasks/                
│       ├── task1_extract.py 
│       ├── task2_load.py      
│       ├── task3_clean.py     
│       └── task4_insert.py    
│
├── dashboard/                  
│   └── dashboard.py            
│
├── data/                       
│   ├── raw/                    
│   │   ├── sales.csv
│   │   └── debt.csv
│   └── processed/             
│       └── sales_debt_extracted.csv
│
├── logs/                       
├── postgres_data/             
│
├── docker-compose.yml          
├── requirements.txt            
├── .gitignore                  
└── README.md

How to run :  
1. Clone repo :  
 git clone https://github.com/Phuc1808/sales-debt-management-data-platform.git  
 cd sales-debt-management-data-platform 
2. Start services with Docker :  
docker-compose up -d 
3. Access Airflow UI :  
URL: http://127.0.0.1:8081 
User : lamphucp2
Password : phuc1808
4. Trigger DAG :
Bật DAG sales_debt_dag (bật trigger thủ công)  
5. Access dashboard :  
URL: http://127.0.0.1:8501 