#!/usr/bin/env python3
"""
Streamlit App Launcher for AI Market Trend Analysis

This script launches the Streamlit web application for the AI Market Trend Analysis project.
"""

import subprocess
import sys
import os

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit',
        'pandas',
        'numpy',
        'plotly',
        'yfinance',
        'scikit-learn',
        'tensorflow'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\nInstall missing packages with:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def launch_streamlit():
    """Launch the Streamlit application"""
    print("Launching AI Market Trend Analysis Dashboard...")
    print("=" * 60)
    
    # Check if streamlit_app.py exists
    if not os.path.exists('streamlit_app.py'):
        print("streamlit_app.py not found!")
        print("Make sure you're running this from the project directory.")
        return False
    
    # Launch Streamlit
    try:
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'streamlit_app.py',
            '--server.port', '8501',
            '--server.address', 'localhost',
            '--browser.gatherUsageStats', 'false'
        ])
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped by user")
    except Exception as e:
        print(f"Error launching Streamlit: {e}")
        return False
    
    return True

def main():
    """Main function"""
    print("DHAN-ANUMAAN - AI Market Analysis Dashboard")
    print("=" * 60)
    
    # Check dependencies
    if not check_dependencies():
        return
    
    print("All dependencies are installed")
    print("\n🌐 The dashboard will open in your default web browser")
    print("📱 You can also access it at: http://localhost:8501")
    print("\nPress Ctrl+C to stop the dashboard")
    print("=" * 60)
    
    # Launch the app
    launch_streamlit()

if __name__ == "__main__":
    main()
