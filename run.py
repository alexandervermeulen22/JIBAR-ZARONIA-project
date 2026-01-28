from src.app import app

if __name__ == "__main__":
    print("Starting RMB Zaronia UI...")
    app.run(debug=True, port=5000, use_reloader=False)
