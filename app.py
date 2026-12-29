from src.logger import logging
from src.components.data_ingestion import DataIngestion

if __name__ == "__main__":

    logging.info("The Execution has started")

    try:
        data_ingestion = DataIngestion()

        train_data, test_data = data_ingestion.initiate_data_ingestion()

        print("Train Data:", train_data)
        print("Test Data:", test_data)

    except Exception as e:
        logging.error(str(e))
        raise