import pandas as pd
import numpy as np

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
    df = normalize_values(df)
    df = handle_missing(df)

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
    Infers semantic intent of columns without mutating data.

    Priority order:
    1. Identifier columns → string
    2. Existing numeric columns → keep numeric
    3. Mostly-numeric string columns → numeric
    4. Everything else → keep as string
    """

    inferred_types = {}

    identifier_keywords = ("phone", "mobile", "tel", "zip", "postcode", "id")

    for col in df.columns:
        col_name = col.lower()

        # 1. IDENTIFIERS OVERRIDE EVERYTHING
        if any(k in col_name for k in identifier_keywords):
            inferred_types[col] = "string"
            continue

        # 2. ALREADY NUMERIC → KEEP
        if pd.api.types.is_numeric_dtype(df[col]):
            inferred_types[col] = "numeric"
            continue

        # 3. TRY NUMERIC CONVERSION HEURISTIC
        temp = pd.to_numeric(df[col], errors="coerce")
        success_ratio = temp.notna().sum() / len(temp)

        if success_ratio > 0.95:
            inferred_types[col] = "numeric"
        else:
            inferred_types[col] = "string"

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
    Normalize and canonicalize values.

    - Trim/lowercase string-like and category columns.
    - Map common boolean-like tokens to canonical "true"/"false".
    - Convert numeric 0/1 columns that are clearly categorical to canonical strings.
    - Normalize actual boolean dtypes (including pandas nullable boolean).
    - Preserve NaNs.
    """
    _map = {
        "yes": "true", "y": "true", "true": "true", "1": "true", "t": "true",
        "no": "false", "n": "false", "false": "false", "0": "false", "f": "false",
    }

    # string-like and category columns
    string_cols = df.select_dtypes(include=["object", "string", "category"]).columns
    for c in string_cols:
        s = df[c].astype(str).str.strip().str.lower()
        s = s.replace({"nan": pd.NA, "none": pd.NA})
        s = s.replace(_map)
        df[c] = s.where(~s.isna(), pd.NA)

    # explicit boolean dtype normalization (covers numpy bool_ and pandas nullable boolean)
    bool_cols = [c for c in df.columns if pd.api.types.is_bool_dtype(df[c])]
    for c in bool_cols:
        df[c] = df[c].map({True: "true", False: "false"})

    # numeric 0/1 -> true/false for columns that are purely 0/1
    for c in df.select_dtypes(include=[np.number]).columns:
        uniq = set(pd.Series(df[c].dropna().unique()).tolist())
        if uniq and uniq.issubset({0, 1}):
            df[c] = df[c].map({1: "true", 0: "false"})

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