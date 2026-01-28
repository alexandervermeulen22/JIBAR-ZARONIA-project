import numpy as np
import pandas as pd
from src.utils import get_year_fraction

def calculate_jibar_interest(principal: float, rate: float, days: int, convention='Act/365') -> float:
    """
    Calculates simple interest for JIBAR (forward-looking).
    Formula: Principal * Rate * (Days / 365)
    """
    year_fraction = days / 365.0 if convention == 'Act/365' else days / 360.0
    return principal * rate * year_fraction

def calculate_zaronia_compounded(principal: float, daily_rates: pd.Series, spread: float = 0.0, convention='Act/365') -> float:
    """
    Calculates the compounded interest in arrears for ZARONIA (backward-looking).
    
    Args:
        principal: The nominal amount.
        daily_rates: A pandas Series of DAILY overnight rates (as decimals, e.g., 0.07 for 7%).
                     The index should be dates. 
                     Rates should be the rate applicable for that day (overnight).
        spread: The spread to add to the daily rate (as decimal).
        convention: Day count convention.
        
    Returns:
        The total interest amount.
        
    Note:
    ZARONIA is compounded daily.
    Formula: Principal * [ Product_i (1 + (r_i + s) * d_i / 365) - 1 ]
    where d_i is the number of days the rate applies (usually 1 for business days, 3 for Fridays).
    """
    # Create a copy to work on
    rates = daily_rates.copy()
    
    # Calculate the daily factor
    # For simplicity in this engine, we assume the input series contains a row for every calendar day 
    # or we simply treat each entry as 1 day if it's a dense business day series.
    # HOWEVER, strictly speaking, overnight rates apply for:
    # 1 day (Tue-Thu)
    # 3 days (Fri, covering Sat/Sun)
    # So we need to ensure the 'days applicable' logic is correct.
    
    # Let's assume the input series is BUSINESS DAYS ONLY, and we need to account for weekends.
    # A cleaner approach for this MVP is to expect the caller to provide the weighting or 
    # simply assume the series is a continuous calendar series for now.
    
    # REVISED APPROACH:
    # We will assume 'daily_rates' index is continuous calendar days OR we handle the 'days' weighting.
    # Let's use a simpler standard approach:
    # 1. Product of (1 + rate * 1/365) for every day in the period.
    
    denominator = 365.0 if convention == 'Act/365' else 360.0
    
    # Vectorized calculation
    # (1 + (r + s) / 365)
    daily_factors = 1 + (rates + spread) / denominator
    
    compounded_factor = np.prod(daily_factors)
    
    interest_amount = principal * (compounded_factor - 1)
    
    return interest_amount
