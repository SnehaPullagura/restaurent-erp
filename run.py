"""
RestaurantOS ERP — Master Application Launcher & Runner
Entrypoint script for launching the unified RestaurantOS backend API server and frontend interface.
"""
import os
import sys
import subprocess
import uvicorn

def main():
    print("=" * 70)
    print(" RestaurantOS ERP — Enterprise Restaurant Management & Intelligence ")
    print("=" * 70)
    print("Starting FastAPI Backend Engine on http://127.0.0.1:8000 ...")
    print("API Documentation available at: http://127.0.0.1:8000/docs")
    print("=" * 70)

    # Change to backend directory and launch uvicorn
    backend_dir = os.path.join(os.path.dirname(__file__), "backend")
    sys.path.insert(0, backend_dir)
    os.chdir(backend_dir)

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)

if __name__ == "__main__":
    main()
