import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_data():
    # Generate dates from 2024-01-01 to 2026-12-31
    start_date = datetime(2024, 1, 1)
    end_date = datetime(2026, 12, 31)
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Base rate logic (approximating SARB repo rate trajectory)
    # Assume 8.25% start, maybe some small fluctuations
    rates = []
    current_rate = 0.0825
    
    np.random.seed(42)
    
    for date in date_range:
        # Random daily fluctuation
        shock = np.random.normal(0, 0.0001) # 1 bp vol
        
        # Mean reversion to 8.25%
        current_rate += 0.1 * (0.0825 - current_rate) + shock
        
        # Ensure it stays positive and realistic
        final_rate = max(0.0, current_rate)
        
        # Format as numerical value (0.0825)
        rates.append(final_rate)
        
    df = pd.DataFrame({
        'Date': date_range,
        'Rate': rates
    })
    
    # Save to CSV
    output_path = 'data/zaronia_rates.csv'
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} records to {output_path}")

if __name__ == "__main__":
    generate_data()
