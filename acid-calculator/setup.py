#!/usr/bin/env python3
"""
Setup script for Acid Calculator Backend
This script helps users set up the Flask backend for the acid calculator application.
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required Python packages"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Required packages installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install required packages")
        return False

def main():
    print("🔧 Setting up Acid Calculator Backend...")
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found!")
        return
    
    # Install requirements
    if install_requirements():
        print("\n🎉 Setup completed successfully!")
        print("\nTo run the server:")
        print("   python app.py")
        print("\nThen access the API at http://localhost:5000")
    else:
        print("\n❌ Setup failed!")

if __name__ == "__main__":
    main()