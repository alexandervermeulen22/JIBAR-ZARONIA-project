# RMB Zaronia Valuation Engine

## Overview
This tool is a comprehensive financial valuation engine designed to compare swap contracts benchmarked against the legacy **JIBAR** (Johannesburg Interbank Average Rate) versus the new **ZARONIA** (South African Rand Overnight Index Average) reference rate.

As the South African financial market transitions to ZARONIA, this tool aids financial analysts at RMB (Rand Merchant Bank) in quantifying the valuation differences and financial impact of this transition on interest rate swaps.

## Features
- **Accurate Valuation Models**:
  - **Fixed Leg**: Standard simple interest.
  - **JIBAR Leg**: Forward-looking simple interest.
  - **ZARONIA Leg**: Backward-looking compounded interest in arrears.
- **Premium User Interface**: A modern, responsive web application for client presentations.
- **Realistic Data Simulation**: Uses a generated dataset of ZARONIA rates (2024–2026) that mimics actual market behavior (daily fluctuations, mean reversion).
- **Report Export**: Download detailed CSV reports of the valuation analysis.

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation
1.  Clone the repository or extract the project files.
2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application
1.  **Generate Data** (Optional, creates `data/zaronia_rates.csv`):
    ```bash
    python generate_data.py
    ```
    *Note: A dataset is already generated for the demo.*

2.  **Launch the Web Server**:
    ```bash
    python run.py
    ```

3.  **Access the UI**:
    Open your web browser and navigate to:
    `http://127.0.0.1:5000`

## Interface Guide
1.  **Parameters**: Enter the principal amount, start/end dates, and applicable rates.
2.  **Calculate**: Click "Calculate Valuation" to see the comparison.
    - *Green/Red indicators highlight the financial impact.*
3.  **Export**: Click "Download Report" to save a standard CSV file with the summary and daily rate breakdown.

## Technical Details
- **Backend**: Flask (Python) with Pandas/NumPy for financial calculations.
- **Frontend**: HTML5, CSS3 (Glassmorphism design), Vanilla JavaScript.
- **Data Source**: The application loads daily ZARONIA rates from `data/zaronia_rates.csv` at startup. This CSV mimics the structure of SARB historical data exports.

---
*Built for RMB Zaronia Project.*
