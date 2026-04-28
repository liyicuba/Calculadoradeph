#!/usr/bin/env python3
"""
Simple script to start the Flask server
"""

import os
import sys
import subprocess

def main():
    print("Starting Acid Calculator Backend Server...")
    print("=========================================")
    
    try:
        # Run the Flask app
        subprocess.run([sys.executable, "app.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error starting server: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()