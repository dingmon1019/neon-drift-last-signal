python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name neon-drift main.py
Write-Host "Build done. Check dist/neon-drift.exe"
