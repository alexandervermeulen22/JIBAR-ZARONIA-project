from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
from datetime import datetime
from src.valuation import SwapContract, compare_valuation

app = Flask(__name__)

# Load rates on startup
try:
    RATES_DF = pd.read_csv('data/zaronia_rates.csv')
    RATES_DF['Date'] = pd.to_datetime(RATES_DF['Date'])
    RATES_DF.set_index('Date', inplace=True)
    print("Loaded ZARONIA rates successfully.")
except Exception as e:
    print(f"Warning: Could not load rates file: {e}")
    RATES_DF = pd.DataFrame()

@app.route('/')
def index():
    return render_template('index.html')

def get_valuation_results(data):
    principal = float(data.get('principal', 1000000))
    start_date = pd.Timestamp(data.get('start_date'))
    end_date = pd.Timestamp(data.get('end_date'))
    fixed_rate = float(data.get('fixed_rate', 0.07))
    jibar_rate = float(data.get('jibar_rate', 0.07))
    zaronia_spread = float(data.get('zaronia_spread', 0.0))
    
    if end_date <= start_date:
            raise ValueError("End date must be after start date.")

    contract = SwapContract(principal, start_date, end_date, fixed_rate)
    
    # Get rates from loaded CSV
    if not RATES_DF.empty:
        # Slice the dataframe
        mask = (RATES_DF.index >= start_date) & (RATES_DF.index < end_date)
        relevant_rates = RATES_DF.loc[mask, 'Rate']
        
        # If we don't have enough data, fallback or error? 
        # For demo: fill missing with last available or mean
        if relevant_rates.empty:
             # Fallback logic if date out of range
             dates = pd.date_range(start=start_date, end=end_date, freq='D')[:-1]
             relevant_rates = pd.Series([0.0825]*len(dates), index=dates)
        else:
             # Reindex to ensure every day is covered if gaps exist (simplified)
             pass
        zaronia_rates = relevant_rates
    else:
        # Fallback to random if file missing
        dates = pd.date_range(start=start_date, end=end_date, freq='D')[:-1]
        zaronia_rates = pd.Series([jibar_rate]*len(dates), index=dates)

    results = compare_valuation(contract, jibar_rate, zaronia_rates, zaronia_spread)
    
    return results, zaronia_rates

@app.route('/api/calculate', methods=['POST'])
def calculate():
    try:
        data = request.json
        results, _ = get_valuation_results(data)
        
        formatted = {}
        serializable_results = {}
        
        for k, v in results.items():
            if isinstance(v, (int, float, np.float64, np.float32)):
                formatted[k] = f"{v:,.2f}"
                serializable_results[k] = float(v)
            else:
                formatted[k] = str(v)
                serializable_results[k] = str(v)

        return jsonify({
            "success": True,
            "results": serializable_results,
            "formatted_results": formatted
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/api/export', methods=['POST'])
def export_report():
    try:
        data = request.json
        results, zaronia_rates = get_valuation_results(data)
        
        # Create a detailed dataframe for export
        # We will list each day and its rate
        export_df = pd.DataFrame({
            'Date': zaronia_rates.index,
            'ZARONIA Rate': zaronia_rates.values
        })
        
        # Add summary stats or headers as metadata? 
        # For simplicity, let's just dump the daily rates + total valuation summary at the top?
        # CSV format:
        # Summary...
        # ...
        # Daily Rates...
        # Date, Rate
        
        csv_buffer = "Valuation Summary\n"
        for k, v in results.items():
            csv_buffer += f"{k},{v}\n"
        
        csv_buffer += "\nDaily ZARONIA Rates Used\n"
        csv_buffer += export_df.to_csv(index=True)
        
        return jsonify({
            "success": True,
            "csv_content": csv_buffer,
            "filename": "rmb_valuation_report.csv"
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
