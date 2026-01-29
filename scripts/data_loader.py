"""
Data loading utilities for solar farm data
"""
import pandas as pd
import numpy as np
from typing import Optional

def load_solar_data(filepath: str, parse_dates: bool = True) -> pd.DataFrame:
    """
    Load solar radiation data from CSV file
    
    Args:
        filepath: Path to the CSV file
        parse_dates: Whether to parse timestamp column as datetime
    
    Returns:
        DataFrame with solar data
    """
    df = pd.read_csv(filepath)
    
    if parse_dates and 'Timestamp' in df.columns:
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
        df.set_index('Timestamp', inplace=True)
    
    return df

def get_data_info(df: pd.DataFrame) -> dict:
    """
    Get basic information about the dataset
    
    Args:
        df: Input DataFrame
    
    Returns:
        Dictionary with dataset information
    """
    info = {
        'shape': df.shape,
        'columns': df.columns.tolist(),
        'dtypes': df.dtypes.to_dict(),
        'missing_values': df.isnull().sum().to_dict(),
        'memory_usage': df.memory_usage(deep=True).sum()
    }
    return info
