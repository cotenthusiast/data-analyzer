import pandas as pd

def read_csv(path):
    """
    Reads a CSV file from the specified file path into a pandas DataFrame.

    Args:
        path (str): The path to the CSV file to be read.

    Returns:
        pandas.DataFrame: The DataFrame containing the CSV data.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        pd.errors.EmptyDataError: If the CSV file is empty.
        pd.errors.ParserError: If the CSV file cannot be parsed.
    """
    return pd.read_csv(path,dtype=str)

def input_csv_path():
    """
    Prompts the user to input a CSV file path.

    Returns:
        str: The file path entered by the user.
    """
    path = input("Enter the path to the CSV file: ").strip()
    return path
