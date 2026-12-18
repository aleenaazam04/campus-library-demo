"""Entry point for the Campus Library Portal."""
from library import create_app

app = create_app()

if __name__ == "__main__":
    # Intentionally insecure: debug mode and binding to every network interface.
    app.run(host="0.0.0.0", port=5000, debug=True)
