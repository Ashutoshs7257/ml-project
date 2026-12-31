import os
import sys
import pickle
import numpy as np
import pandas as pd
import psycopg

from dotenv import load_dotenv
from sklearn.metrics import r2_score
from sklearn.model_selection import GridSearchCV

from src.exception import CustomException
from src.logger import logging


# Load environment variables
load_dotenv()


# Database configuration
host = os.getenv("host")
user = os.getenv("user")
password = os.getenv("password")
database = os.getenv("database")


# Read SQL data
def read_sql_data():
    logging.info("Reading SQL Database Started")

    try:
        mydb = psycopg.connect(
            host=host,
            user=user,
            password=password,
            dbname=database
        )

        logging.info("Database connection established")

        df = pd.read_sql_query(
            'SELECT * FROM students',
            mydb
        )

        mydb.close()

        logging.info("SQL data reading completed")

        return df

    except Exception as ex:
        raise CustomException(ex, sys)
 
 # Save object
def save_object(file_path, obj):
    try:
        dir_path = os.path.dirname(file_path)

        os.makedirs(dir_path, exist_ok=True)

        with open(file_path, "wb") as file_obj:
            pickle.dump(obj, file_obj)

    except Exception as e:
        raise CustomException(e, sys)

# Evaluate models
def evaluate_models(X_train, y_train, X_test, y_test, models, param):

    try:
        report = {}

        for i in range(len(list(models))):

            model_name = list(models.keys())[i]
            model = list(models.values())[i]

            para = param[model_name]

            logging.info(f"Training started for {model_name}")

            gs = GridSearchCV(
                model,
                para,
                cv=3,
                scoring='r2',
                n_jobs=-1
            )

            gs.fit(X_train, y_train)

            best_model = gs.best_estimator_

            # Update model dictionary with best model
            models[model_name] = best_model

            # Predictions
            y_train_pred = best_model.predict(X_train)
            y_test_pred = best_model.predict(X_test)

            # Evaluation
            train_model_score = r2_score(
                y_train,
                y_train_pred
            )

            test_model_score = r2_score(
                y_test,
                y_test_pred
            )

            report[model_name] = test_model_score

            logging.info(
                f"{model_name} Train R2: {train_model_score}"
            )

            logging.info(
                f"{model_name} Test R2: {test_model_score}"
            )

            logging.info(
                f"{model_name} Best Parameters: {gs.best_params_}"
            )

        return report

    except Exception as e:
        raise CustomException(e, sys)


# Load object
def load_object(file_path):
    try:

        with open(file_path, "rb") as file_obj:
            return pickle.load(file_obj)

    except Exception as e:
        raise CustomException(e, sys)