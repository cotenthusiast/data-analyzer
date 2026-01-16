import pandas as pd

def summarization_engine(df, group_col, value_cols, agg):
    '''
    Summarizes the DataFrame by grouping on a specified column and applying an aggregation function to selected numeric columns.
        
    :param df: The input DataFrame.
    :param group_col: The column to group by.
    :param value_cols: The numeric columns to aggregate.
    :param agg: The aggregation function to apply (mean, median, sum).
    '''
    return (
        df
        .groupby(group_col)[value_cols]
        .agg(agg)
    )

def summarization_validator(df, group_col, value_cols, agg):
    '''
    Validates the inputs for the summarization engine.
    
    :param df: The input DataFrame.
    :param group_col: Column to group by.
    :param value_cols: List of numeric columns to aggregate.
    :param agg: Aggregation function to apply (mean, median, sum).
    '''
    if group_col not in df.columns:
        raise ValueError("Invalid group by column")
    for col in value_cols:
        if col not in df.columns:               
            raise ValueError(f"Numeric column '{col}' not found in dataframe")
    if agg not in ['mean', 'median', 'sum']:
        raise ValueError("Invalid aggregation function")

def summarization_input(df):
    '''
    Gathers user input for the summarization analysis.

    :param df: Input dataframe
    :return: group_col, value_cols, agg
    '''
    print("Available columns:")
    print(df.columns.tolist())
    group_col = input("Group by column: ").strip()
    agg = input("Aggregation (mean, median, sum): ").strip()
    value_cols_input = input("Enter numeric columns separated by commas (default all): ").strip()
    if value_cols_input:
        value_cols = [col.strip() for col in value_cols_input.split(",")]
    else:
        value_cols = df.select_dtypes(include=['number']).columns.tolist()
    return group_col, value_cols, agg  

def summarization_interface(df):
    '''
    Interface for the summarization analysis.

    :param df: Input dataframe
    :return: Summary DataFrame
    '''
    while True:
        try:
            group_col, value_cols, agg = summarization_input(df)
            summarization_validator(df, group_col, value_cols, agg)
            result = summarization_engine(df, group_col, value_cols, agg)
            break
        except Exception as e:
            print(f"Error: {e}")
    print(f"\nSummary grouped by '{group_col}' ({agg}):\n")
    print(result.to_string())
    return result