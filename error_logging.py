try:
    x = 10 / 0
    print(x)
except ZeroDivisionError:
    print("Cannot divide by zero")
#these are the standard expects:-
ZeroDivisionError
ValueError
TypeError
NameError
IndexError
KeyError
FileNotFoundError
ImportError
ModuleNotFoundError
AttributeError
RuntimeError


import logging
logging.basicConfig(level=logging.INFO)
logging.info("Pipeline started")
logging.error("File not found")


import logging
import pandas as pd

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    logging.info("Program started.")

    # Reading the CSV file
    logging.info("Reading movies.csv...")
    data = pd.read_csv("movies.csv")

    logging.info(f"File loaded successfully. Total rows: {len(data)}")

    # Display first 5 rows
    print(data.head())

    logging.info("Program completed successfully.")

except FileNotFoundError:
    logging.error("movies.csv was not found in the current directory.")

except pd.errors.EmptyDataError:
    logging.error("The CSV file is empty.")

except Exception as e:
    logging.exception(f"Unexpected error occurred: {e}")