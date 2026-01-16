import pandas as pd

def clean_dataset(df):
    """
    Performs a full data cleaning pipeline on the input DataFrame.

    The following steps are applied in order:
    1. normalize_columns: standardizes column names (lowercase, underscores, stripped).
    2. inspect_schema: inspects column types and suggests corrections.
    3. enforce_types: converts columns to the suggested types.
    4. handle_missing: deals with missing or NaN values appropriately.
    5. normalize_values: standardizes formats, trims strings, fixes inconsistencies.
    6. validate_constraints: checks for logical or domain-specific constraints.

    Args:
        df (pandas.DataFrame): The raw input DataFrame to be cleaned.

    Returns:
        pandas.DataFrame: The cleaned and processed DataFrame.
    """
    df = normalize_columns(df)
    inferred_types = inspect_schema(df) 
    df = enforce_types(df, inferred_types)
    df = handle_missing(df)
    df = normalize_values(df)
    # validate_constraints(df) (optional, depending on implementation)
    return df

def normalize_columns(df):
    """
    Standardizes the column names of a DataFrame for consistent access and readability.

    Specifically, this function:
    - Strips leading and trailing whitespace from column names.
    - Converts all characters to lowercase.
    - Replaces spaces with underscores.

    Args:
        df (pandas.DataFrame): The DataFrame whose columns will be normalized.

    Returns:
        pandas.DataFrame: The same DataFrame with normalized column names.
    """
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    return df

def inspect_schema(df):
    """
    Inspects the schema of a DataFrame and infers corrected data types for each column 
    without modifying the original data.

    For each column:
    - If more than 95% of values can be converted to numeric, the inferred type will be numeric.
    - Otherwise, the inferred type remains as the original type.

    Returns:
        dict: Mapping of column names to inferred data types.
    """
    inferred_types = {}
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            inferred_types[col] = "keep"
            continue

        temp = pd.to_numeric(df[col], errors="coerce")
        success_ratio = temp.notna().sum() / len(temp)
        if success_ratio > 0.95:
            inferred_types[col] = "numeric"
        else:
            inferred_types[col] = "keep"
    return inferred_types


def enforce_types(df, inferred_types):
    """
    Enforces the inferred data types on the DataFrame columns.

    Args:
        df (pandas.DataFrame): The DataFrame to enforce types on.

    Returns:
        pandas.DataFrame: The DataFrame with enforced data types.
    """
    for col in df.columns:
        if inferred_types.get(col) == "numeric":
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df

def handle_missing(df):
    """
    Handles missing or NaN values in the DataFrame.

    Strategy:
    - For numeric columns, fill NaNs with the column mean.
    - For categorical columns (assumption based on heurestic value), fill NaNs with the mode (most frequent value).
    - For other string columns, fill NaNs with a placeholder string 'missing'.
    - Ignore date and boolean columns for this implementation.

    Args:
        df (pandas.DataFrame): The DataFrame to handle missing values in.

    Returns:
        pandas.DataFrame: The DataFrame with missing values handled.
    """
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].mean())
        elif df[col].dtype == object:
            if len(df) > 0:
                heuristic = df[col].nunique() / len(df)
                if heuristic < 0.05:  
                    if not df[col].mode().empty:
                        df[col] = df[col].fillna(df[col].mode()[0])
                else:
                    df[col] = df[col].fillna("missing")
    return df
    
def normalize_values(df):
    """
    Normalizes string values in the DataFrame for consistency.

    Operations:
    - Strip leading and trailing whitespace.
    - Convert to lowercase.

    Applies only to string-like columns and preserves NaN values.
    """
    string_cols = df.select_dtypes(include=["object", "string"]).columns
    for col in string_cols:
        df[col] = df[col].str.strip().str.lower()
    return df

def validate_constraints(df):
    """
    Validates logical or domain-specific constraints on the DataFrame.

    Example constraints:
    - Numeric columns should be non-negative.
    - Date columns should not be in the future.

    Raises:
        ValueError: If any constraint is violated.
    """
    # Example constraint: numeric columns should be non-negative