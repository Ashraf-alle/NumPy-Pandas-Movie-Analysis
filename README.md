# NumPy and Pandas – Movie Data Analysis

## Project Overview
This beginner-level Python project demonstrates basic NumPy operations and Pandas DataFrame operations using a movie dataset (`movies.csv`).

## Dataset
- File: `movies.csv`
- Rows: 1,629
- Columns: 18
- Includes movie titles, release information, genres, IMDb ratings, votes, and other movie details.

## Concepts Covered

### NumPy
- Creating a NumPy array from IMDb ratings
- Array slicing
- Maximum and minimum values
- Mean (average) calculation

### Pandas
- Reading a CSV file into a DataFrame
- Displaying the first five rows
- Viewing DataFrame information
- Selecting a column
- Filtering movies with IMDb ratings above 8
- Sorting movies by IMDb rating
- Checking missing values

## Project Structure

```text
NumPy-Pandas-Movie-Analysis/
├── assignment.py
├── movies.csv
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements
- Python 3.10 or newer
- NumPy
- Pandas

## Installation and Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

4. Run the program:

```bash
python assignment.py
```

On Windows, if `python` is not recognized, use the path to your installed Python executable, for example:

```powershell
D:\Python311\python.exe -m pip install -r requirements.txt
D:\Python311\python.exe assignment.py
```

## Expected Output
The program displays:
- The first five movie records
- The first ten IMDb ratings
- Maximum, minimum, and average IMDb ratings
- DataFrame information
- Movie titles
- Movies with IMDb ratings above 8
- The top ten movies by IMDb rating
- Missing-value counts for each column

## Author
Ashraf

## Note
Keep `movies.csv` in the same folder as `assignment.py`. The script uses a path relative to its own location, so it can be run from another working directory as well.
