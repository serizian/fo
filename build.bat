@echo off
echo Installing requirements...
pip install customtkinter pandas openpyxl odfpy pyinstaller

echo Building Windows Executable...
pyinstaller --onefile --windowed --name="CSV_Converter" app.py

echo Build complete! Check the "dist" folder for the executable.
pause
