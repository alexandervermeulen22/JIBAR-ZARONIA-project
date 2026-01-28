import numpy as np
import pandas as pd
from datetime import date, timedelta

def get_year_fraction(start_date: pd.Timestamp, end_date: pd.Timestamp, convention='Act/365') -> float:
    """
    Calculates the year fraction between two dates based on the specified convention.
    Default is Act/365 which is standard for ZAR money market.
    """
    days = (end_date - start_date).days
    
    if convention == 'Act/365':
        return days / 365.0
    elif convention == 'Act/360':
        return days / 360.0
    else:
        raise ValueError(f"Unknown day count convention: {convention}")

def generate_business_days(start_date: pd.Timestamp, end_date: pd.Timestamp) -> pd.DatetimeIndex:
    """
    Generates a range of business days between start and end dates.
    Note: Ideally this would exclude SA public holidays.
    """
    return pd.bdate_range(start=start_date, end=end_date)

def generate_mock_zaronia_rates(start_date: pd.Timestamp, end_date: pd.Timestamp, volatility: float = 0.0005, base_rate: float = 0.0825) -> pd.Series:
    """
    Generates a mock series of overnight rates for testing.
    """
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    # Random walk
    changes = np.random.normal(loc=0, scale=volatility, size=len(dates))
    rates = base_rate + np.cumsum(changes)
    # Ensure no negative rates for this simple mock (though possible in reality)
    rates = np.maximum(rates, 0.0)
    
    return pd.Series(rates, index=dates)
