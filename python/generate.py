# Import dataframe, random-sampling, and filesystem utilities.
import pandas as pd
import numpy as np
from pathlib import Path

# Find the input CSV and generated output files beside this script.
DATA_DIR = Path(__file__).resolve().parent

# Read the cleaned source data used to create book records.
cleaned_data = pd.read_csv(DATA_DIR/"Cleaned_data.csv")

# Define the sample names used to generate member records.
first_names = [
    'John','James','David','Mary',
    'Sarah','Grace','Daniel',
    'Michael','Joy','Peter'
]
last_names = [
    'Smith','Johnson','Brown',
    'Williams','Jones',
    'Taylor','Davis'
]


def generate_members(first_names, last_names):
    # Randomly select 200 first and last names for synthetic members.
    first_names = np.random.choice(first_names, 200)
    last_names = np.random.choice(last_names, 200)

    # Generate a phone number and example email for each selected name pair.
    Phone = [f"080{np.random.randint(10000000, 99999999)}" for _ in range(200)]
    Email = [f"{first.lower()}.{last.lower()}@example.com" for first, last in zip(first_names, last_names)]
   

    # Return the generated member fields as a dataframe.
    members = pd.DataFrame({
    'FirstName': first_names,
    'LastName': last_names,
    'Email': Email,
    'Phone': Phone
    })
    return members




def generate_books(cleaned_data):
        # Select the source columns and rename them for the destination table.
        books = cleaned_data[['title',
                    'isbn10',
                    'published_year',
                    'categories',
                    'authors']]       
        books = books.rename(columns={
            'title': 'Title',
            'isbn10': 'ISBN',
            'published_year': 'PublicationYear',
            'categories': 'Genre',
            'authors': 'Author'
        })

        available = np.random.choice(
                    [1,2,3,4,5,10,15],
                    size=len(books),
                    p=[0.25,0.25,0.20,0.10,0.10,0.07,0.03]
                )
        # Assign random available-copy counts using weighted probabilities.
        books['AvailableCopies'] = available
        return books


def generate_loans():
        # Assign loan dates randomly between January 1, 2024 and two years later.
        loansdate = pd.to_datetime('2024-01-01') + pd.to_timedelta(
            np.random.randint(0, 730, 500), unit='D')   

        # Set a 14-day return period for every loan.
        duedate = pd.Timedelta(days=14)

        # Generate a random return date five to 24 days after each loan.
        returndate = pd.to_timedelta(
                np.random.randint(5, 25, 500),
                unit='D' )

        # Return the generated loan dates in the expected table format.
        loans = pd.DataFrame({
            'LoanDate': loansdate,
            'DueDate': loansdate + duedate,
            'ReturnDate': loansdate + returndate })
        return loans

'''
# Generate loan records and save them for the database-loading script.
loans = generate_loans()
loans.to_csv(DATA_DIR/'loans.csv', index= False)

# Generate member records and save them as a CSV.
members = generate_members(first_names, last_names)
members.to_csv(DATA_DIR / 'Members.csv', index=False)


# Generate book records from the cleaned source and save them as a CSV.
books = generate_books(cleaned_data)
books.to_csv(DATA_DIR / 'books.csv',index = False)'''