# Data-analyzer v1.0

A general-purpose Python data analysis tool for summarizing and comparing datasets.  
The program allows you to:

- Preview datasets
- Summarize numeric columns by grouping on a chosen categorical column
- Compare two groups in a dataset and calculate absolute and relative differences
- Clean and normalize column names and values

## Features

1. **Preview Dataset**  
   Quickly inspect the dataset to understand available columns and sample data.

2. **Summarization**  
   - Group by a categorical column  
   - Aggregate numeric columns using mean, median, or sum  

3. **Comparison**  
   - Compare two conditions within a categorical column  
   - Calculate absolute and relative differences for numeric columns  
   - Supports boolean and numeric category columns

4. **Data Cleaning Utilities**  
   - Normalize column names (lowercase, replace spaces with underscores)  
   - Trim and lowercase string columns  
   - Inspect schema and enforce types  
   - Handle missing values (basic handling)  

## Example Dataset

An example CSV is included (`examples/Messy_Empmloyee_dataset.csv`). **Note:** The dataset is messy, and the program cannot fix all issues. Some problems are above my current level, so users are encouraged to provide their own clean datasets for full functionality.

## How to Run

```bash
python main.py
```

## Follow the prompts to select an analysis type:
0. Preview dataset
1. Summarization
2. Comparison
3. Exit

## Requirements

- Python 3.11+
- pandas
- numpy
- Install dependencies via:

```bash
pip install pandas numpy
```

## Project Status
- Basic cleaning and normalization implemented
- Summarization and comparison modules functional
- Visualization not yet implemented (future work)
- capability to import databases and json files in addition to csv (future work)

## Notes

- This project was developed with the assistance of AI tools for code suggestions.
- Users are encouraged to test with their own CSVs for better understanding and flexibility.