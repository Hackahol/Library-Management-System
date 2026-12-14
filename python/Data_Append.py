# Import database, dataframe, path, and author-cleaning utilities.
from sqlalchemy import create_engine
import pandas as pd
from datacleaning import author_cleaning
from pathlib import Path

# Create a connection engine for the local SQL Server library database.
engine = create_engine(
    "mssql+pyodbc://localhost/LibraryManagementSystem"
    "?driver=ODBC+Driver+17+for+SQL+Server"
)


# Resolve the data folder relative to this script so it works from any
# current working directory.
DATA_DIR = Path(__file__).resolve().parent/"Data"

# Load source files and derive the author rows expected by the Authors table.
members = pd.read_csv(DATA_DIR/"Members.csv")
books = pd.read_csv(DATA_DIR/'books.csv')
dt= pd.read_csv(DATA_DIR/'cleaned_data.csv')
authors = author_cleaning(dt)
loans = pd.read_csv(DATA_DIR/'loans.csv')

# Older generated files label author names as AuthorID. Rename that source
# column before joining it to the database's numeric AuthorID values.
if 'Author' not in books.columns and 'AuthorID' in books.columns:
    books = books.rename(columns={'AuthorID': 'Author'})

# Stop early with a clear message if the books file has no author-name field.
if 'Author' not in books.columns:
    raise ValueError("books.csv must contain an 'Author' column.")



# Read authors already stored in the database to map names to their IDs.
authors_db = pd.read_sql(
    """
    SELECT
        AuthorID,
        FirstName,
        LastName
    FROM Authors
    """,
    engine
)

# Build the full-name key used to match the book data against the author table.
authors_db['AuthorName'] = (
    authors_db['FirstName']
    + ' '
    + authors_db['LastName']
)

# Keep one database ID per author name to prevent duplicate matches from
# expanding book rows during the merge.
authors_db = authors_db.sort_values('AuthorID').drop_duplicates(
    subset='AuthorName'
)

# Attach the matching database AuthorID to each book using its author name.
books = books.merge(
    authors_db[['AuthorID', 'AuthorName']],
    left_on='Author',
    right_on='AuthorName',
    how='left'
)

# Remove merge-only text columns and retain just the columns defined by Books.
books = books.drop(columns=['Author', 'AuthorName'])
books = books[
    ['Title', 'ISBN', 'PublicationYear', 'Genre', 'AvailableCopies', 'AuthorID']
].dropna()




# Read existing IDs so loan rows can reference database records.
books_db = pd.read_sql(
    "SELECT BookID FROM Books",
    engine
)
members_db = pd.read_sql(
    "SELECT MemberID FROM Members",
    engine
)

# Assign the retrieved IDs to the loan rows.
loans['BookID'] = books_db
loans['MemberID'] = members_db


'''
# Insert cleaned author records into the Authors table.
authors.to_sql(
    'Authors',
    con=engine,
    if_exists='append',
    index=False
)


# Insert the books, including their resolved foreign-key AuthorIDs.
books.to_sql(
    'Books',
    con=engine,
    if_exists='append',
    index=False
) 


# Insert generated member records into the Members table.
members.to_sql(
'Members',
con=engine,
if_exists='append',
index=False
)


# Insert loan records into the Loans table.
loans.to_sql(
    'Loans',
    con=engine,
    if_exists='append',
    index=False
)'''
