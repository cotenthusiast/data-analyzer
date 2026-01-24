import pandas as pd
import numpy as np

def _str_to_bool(s: str) -> bool:
    """Converts a string input into a boolean value."""
    return s.lower() in ("true", "1", "yes")

def comparison_engine(df, category_col, numeric_cols, conditionA, conditionB, agg):
    '''
    Compares two groups in the DataFrame based on a categorical column and computes absolute and relative differences.

    :param df: Input DataFrame
    :param category_col: Column to categorize by
    :param numeric_cols: Columns to perform numeric comparisons on
    :param conditionA: First condition value in the category column
    :param conditionB: Second condition value in the category column
    :param agg: aggregation function to apply (mean, median, sum)
    :return: DataFrames for group A, group B, absolute difference, and relative difference
    '''
    aggregated = df.groupby(category_col)[numeric_cols].agg(agg)

    group_A = aggregated.loc[conditionA]
    group_B = aggregated.loc[conditionB]

    absolute_difference = group_A - group_B
    relative_difference = (group_A - group_B) / group_B.replace(0, pd.NA) * 100

    return group_A, group_B, absolute_difference, relative_difference

def comparison_input(df):
    '''
    Gathers user input for the comparison analysis.
    
    :param df: Input dataframe
    :return: category_col, numeric_cols, conditionA, conditionB, agg
    '''
    print("Available columns:")
    print(df.columns.tolist())

    category_col = input("Category column: ").strip().lower()
    conditionA = input("Condition A: ").strip().lower()
    conditionB = input("Condition B: ").strip().lower()

    conditionA = "true" if conditionA in ("true", "1", "yes") else "false" if conditionA in ("false", "0", "no") else conditionA
    conditionB = "true" if conditionB in ("true", "1", "yes") else "false" if conditionB in ("false", "0", "no") else conditionB

    identifier_keywords = ("phone", "mobile", "tel", "zip", "postcode", "id", "code", "identifier", "uuid", "guid", "email", "name", "age", "date", "time", "status", "flag", "boolean")

    numeric_cols = [
        col for col in df.select_dtypes(include=[np.number]).columns
        if not any(k in col for k in identifier_keywords)
    ]

    agg = input("Aggregation (mean, median, sum): ").lower().strip()
    return category_col, numeric_cols, conditionA, conditionB, agg

def comparison_validator(df, category_col, numeric_cols, conditionA, conditionB, agg):
    '''
    Validates the inputs for the comparison engine.

    :param df: Input DataFrame
    :param category_col: Column to categorize by
    :param conditionA: First condition value in the category column
    :param conditionB: Second condition value in the category column
    :param numeric_cols: Columns to perform numeric comparisons on
    :param agg: Aggregation function to apply (mean, median, sum)
    '''
    if category_col not in df.columns:
        raise ValueError("Invalid category column")
    if conditionA not in df[category_col].values:
        raise ValueError("Condition A not found in category column")
    if conditionB not in df[category_col].values:
        raise ValueError("Condition B not found in category column")
    if conditionA == conditionB:
        raise ValueError("Conditions must be different")
    if agg not in ['mean', 'median', 'sum']:
        raise ValueError("Invalid aggregation function")
    for col in numeric_cols:
        if col not in df.columns:
            raise ValueError(f"Numeric column '{col}' not found in dataframe")
    
def comparison_interface(df):
    '''
    Interface for the comparison analysis.
    
    :param df: Input dataframe
    ''' 
    while True:
        try:
            category_col, numeric_cols, conditionA, conditionB, agg = comparison_input(df)
            comparison_validator(df, category_col, numeric_cols, conditionA, conditionB, agg)
            results = comparison_engine(df, category_col, numeric_cols, conditionA, conditionB, agg)
            group_A, group_B, abs_diff, rel_diff = results
            break
        except Exception as e:
            print(f"Error: {e}")
    print("metric | A_mean | B_mean | diff | diff_%")
    for col in numeric_cols:
        a = group_A[col]
        b = group_B[col]
        diff = abs_diff[col]
        pct = rel_diff[col]
        a_str = f"{a:.2f}"
        b_str = f"{b:.2f}"
        diff_str = f"{diff:.2f}"
        pct_str = f"{pct:.1f}%" if pd.notna(pct) else "NaN"
        print(f"{col}: {a_str} | {b_str} | {diff_str} | {pct_str}")
