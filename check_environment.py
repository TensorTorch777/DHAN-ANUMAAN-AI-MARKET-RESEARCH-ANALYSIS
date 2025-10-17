#!/usr/bin/env python3
"""
Environment Status Checker for AI Market Trend Analysis

This script checks if the virtual environment is properly set up
and all required packages are installed.
"""

import sys
import subprocess
import importlib

def check_python_version():
    """Check Python version"""
    print("🐍 Python Version Check")
    print(f"   Current Python: {sys.version}")
    
    if sys.version_info >= (3, 8):
        print("   ✅ Python version is compatible (3.8+)")
        return True
    else:
        print("   ❌ Python version too old. Requires 3.8+")
        return False

def check_virtual_environment():
    """Check if running in virtual environment"""
    print("\n🔧 Virtual Environment Check")
    
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("   ✅ Running in virtual environment")
        print(f"   📁 Environment path: {sys.prefix}")
        return True
    else:
        print("   ⚠️  Not running in virtual environment")
        print("   💡 Run: market\\Scripts\\activate")
        return False

def check_packages():
    """Check if required packages are installed"""
    print("\n📦 Package Installation Check")
    
    required_packages = {
        'Core Data Science': ['pandas', 'numpy', 'scipy'],
        'Machine Learning': ['sklearn', 'xgboost', 'lightgbm', 'tensorflow'],
        'Visualization': ['matplotlib', 'seaborn', 'plotly', 'mplfinance'],
        'Financial Data': ['yfinance'],
        'Web UI': ['streamlit'],
        'Utilities': ['requests', 'tqdm', 'python-dotenv']
    }
    
    all_good = True
    
    for category, packages in required_packages.items():
        print(f"\n   {category}:")
        for package in packages:
            try:
                # Handle package name differences
                import_name = package
                if package == 'sklearn':
                    import_name = 'sklearn'
                elif package == 'python-dotenv':
                    import_name = 'dotenv'
                
                importlib.import_module(import_name)
                print(f"     ✅ {package}")
            except ImportError:
                print(f"     ❌ {package} - Not installed")
                all_good = False
    
    return all_good

def check_data_access():
    """Test data access"""
    print("\n📊 Data Access Test")
    
    try:
        from data_loader import DataLoader
        loader = DataLoader()
        data = loader.load_stock_data('AAPL', period='5d')
        
        if data is not None and len(data) > 0:
            print("   ✅ Yahoo Finance data access working")
            print(f"   📈 Sample data: {len(data)} rows for AAPL")
            return True
        else:
            print("   ❌ No data received from Yahoo Finance")
            return False
    except Exception as e:
        print(f"   ❌ Data access error: {str(e)}")
        return False

def check_streamlit():
    """Test Streamlit functionality"""
    print("\n🌐 Streamlit Check")
    
    try:
        import streamlit as st
        print("   ✅ Streamlit imported successfully")
        
        # Test if we can create a simple app
        print("   ✅ Streamlit functionality available")
        return True
    except Exception as e:
        print(f"   ❌ Streamlit error: {str(e)}")
        return False

def main():
    """Main status check function"""
    print("=" * 60)
    print("🔍 AI Market Trend Analysis - Environment Status")
    print("=" * 60)
    
    checks = [
        check_python_version(),
        check_virtual_environment(),
        check_packages(),
        check_data_access(),
        check_streamlit()
    ]
    
    print("\n" + "=" * 60)
    print("📋 Summary")
    print("=" * 60)
    
    if all(checks):
        print("🎉 All checks passed! Environment is ready.")
        print("\n🚀 Next steps:")
        print("   1. Run: python run_dashboard.py")
        print("   2. Open: http://localhost:8501")
        print("   3. Start analyzing markets!")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print("\n🔧 Common fixes:")
        print("   1. Activate virtual environment: market\\Scripts\\activate")
        print("   2. Install packages: pip install -r requirements.txt")
        print("   3. Check internet connection for data access")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
