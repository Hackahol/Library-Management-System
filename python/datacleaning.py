# Import file-path and dataframe utilities.
from pathlib import Path
import pandas as pd

# Resolve the folder containing the source and cleaned CSV files.
DATA_DIR = Path(__file__).resolve().parent / "Data"

# Load the raw source CSV; clean_data applies the row cleanup when called.
dt = pd.read_csv(DATA_DIR / "data.csv")


def clean_data(dt):
    # Remove rows with missing values and keep only the first copy of duplicates.
    dt.dropna(inplace=True)
    dt.drop_duplicates(keep='first', inplace=True)
    return dt


def author_cleaning(dtb):
    # Use the first and last tokens in each source author name for the
    # Authors table's FirstName and LastName fields.
    dtb['FirstName'] = dtb['authors'].str.split().str[0]
    dtb['LastName'] = dtb['authors'].str.split().str[-1]

    # Return only the author fields required by the database table.
    authors = dtb[['FirstName', 'LastName']]
    return authors

''' Optional example: clean the source data and save the result to CSV.
cleaned = clean_data(dt)
cleaned.to_csv(DATA_DIR / "Cleaned_data.csv", index=False)add'''



