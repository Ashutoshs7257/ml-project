import os
import sys
from src.exception import CustomException
from src.logger import logging
import pandas as pd
from dotenv import load_dotenv
import psycopg

load_dotenv()

host = os.getenv("localhost")
user = os.getenv("user")
password = os.getenv("password")
database = os.getenv("database")
    
    
def read_sql_data():
    logging.info("Reading SQL Database Started")
    try:
        mydb=psycopg.connect(
            host=host,
            user=user,
            password=password,
            dbname=database
        )
        logging.info("Connection Established",mydb)
        df=pd.read_sql_query('Select * from students',mydb)
        print(df.head())
        
        return df
    
    except Exception as ex:
        raise CustomException(ex,sys)
    
