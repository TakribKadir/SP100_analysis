#!/usr/bin/env python3
"""
Python Data Analysis Environment Setup Script
Run this script to install all necessary packages for the 30-day learning plan
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ Successfully installed {package}")
    except subprocess.CalledProcessError:
        print(f"❌ Failed to install {package}")

def main():
    print("🚀 Setting up Python Data Analysis Environment...")
    print("=" * 60)
    
    # Core data analysis packages
    packages = [
        "jupyter",
        "jupyterlab", 
        "numpy>=1.21.0",
        "pandas>=1.3.0",
        "matplotlib>=3.4.0",
        "seaborn>=0.11.0",
        "scipy>=1.7.0",
        "plotly>=5.0.0",
        "scikit-learn>=1.0.0",
        "requests>=2.25.0",
        "openpyxl",  # For Excel file support
        "xlrd",      # For older Excel files
        "beautifulsoup4",  # For web scraping
        "lxml",      # For XML/HTML parsing
        "ipywidgets",  # For interactive widgets
        "notebook"   # Jupyter notebook
    ]
    
    print("Installing packages...")
    for package in packages:
        install_package(package)
    
    print("\n" + "=" * 60)
    print("🎉 Environment setup complete!")
    print("\nNext steps:")
    print("1. Run 'jupyter lab' or 'jupyter notebook' to start coding")
    print("2. Test your installation by running: python test_installation.py")
    print("3. Start with Week 1 exercises in the learning plan")

if __name__ == "__main__":
    main()