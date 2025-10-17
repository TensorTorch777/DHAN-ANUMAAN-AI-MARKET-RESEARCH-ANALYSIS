@echo off
echo ========================================
echo AI Market Trend Analysis Environment
echo ========================================
echo.
echo Activating virtual environment 'market'...
call market\Scripts\activate.bat
echo.
echo ✅ Virtual environment activated!
echo.
echo Available commands:
echo   python run_dashboard.py    - Launch Streamlit dashboard
echo   python main_analysis.py    - Run command line analysis
echo   python example_usage.py    - Run examples
echo   streamlit run streamlit_app.py - Direct Streamlit command
echo.
echo Dashboard will be available at: http://localhost:8501
echo.
echo Press any key to continue...
pause > nul
