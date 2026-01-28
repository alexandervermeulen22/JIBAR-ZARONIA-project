import pandas as pd
import numpy as np
from src.calculators import calculate_jibar_interest, calculate_zaronia_compounded
from src.utils import get_year_fraction

class SwapContract:
    def __init__(self, principal: float, start_date: pd.Timestamp, end_date: pd.Timestamp, fixed_rate: float):
        self.principal = principal
        self.start_date = start_date
        self.end_date = end_date
        self.fixed_rate = fixed_rate
    
    def calculate_fixed_leg(self) -> float:
        """
        Calculates the interest on the fixed leg of the swap.
        """
        days = (self.end_date - self.start_date).days
        return calculate_jibar_interest(self.principal, self.fixed_rate, days)

    def calculate_floating_jibar(self, jibar_rate: float) -> float:
        """
        Calculates the interest on the floating leg using JIBAR (Forward looking).
        For a single period swap, this is known at start_date.
        """
        days = (self.end_date - self.start_date).days
        return calculate_jibar_interest(self.principal, jibar_rate, days)

    def calculate_floating_zaronia(self, daily_rates: pd.Series, spread: float = 0.0) -> float:
        """
        Calculates the interest on the floating leg using ZARONIA (Compounded in Arrears).
        """
        return calculate_zaronia_compounded(self.principal, daily_rates, spread)

def compare_valuation(contract: SwapContract, jibar_rate: float, zaronia_rates: pd.Series, zaronia_spread: float = 0.0):
    """
    Compares the interest accrued under JIBAR vs ZARONIA protocols.
    """
    fixed_interest = contract.calculate_fixed_leg()
    jibar_interest = contract.calculate_floating_jibar(jibar_rate)
    zaronia_interest = contract.calculate_floating_zaronia(zaronia_rates, zaronia_spread)
    
    return {
        "Fixed Leg Interest": fixed_interest,
        "JIBAR Floating Interest": jibar_interest,
        "ZARONIA Floating Interest": zaronia_interest,
        "Difference (JIBAR - ZARONIA)": jibar_interest - zaronia_interest,
        "Financial Impact": "Loss for Receiver" if zaronia_interest < jibar_interest else "Gain for Receiver"
    }
