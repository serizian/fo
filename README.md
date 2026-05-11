# CSV Converter

Ein einfaches, modernes Tool, um CSV-Dateien in das XLSX- oder ODS-Format (ODF) zu konvertieren. Die Benutzeroberfläche basiert auf `customtkinter`.

## Funktionen
- CSV-Datei auswählen
- Zielformat wählen (.xlsx oder .ods)
- Konvertierte Datei speichern

## Voraussetzungen (Entwicklung oder Ausführung von Quellcode)
- Python 3.8+
- Erforderliche Pakete:
  ```bash
  pip install customtkinter pandas openpyxl odfpy
  ```

## Ausführen des Skripts
```bash
python app.py
```

## Kompilieren für Windows (portable .exe)
Um das Programm als eigenständige und ausführbare Windows `.exe` zu kompilieren, stellen Sie sicher, dass Python installiert ist, und führen Sie das mitgelieferte Skript aus:

1. Führen Sie `build.bat` aus (z.B. durch Doppelklick in Windows).
2. Das Skript installiert die benötigten Pakete (`pyinstaller` und Abhängigkeiten).
3. Nach Abschluss finden Sie die ausführbare Datei `CSV_Converter.exe` im Ordner `dist/`.
