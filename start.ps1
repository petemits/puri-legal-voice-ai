Write-Host "Starting services"

Start-Process powershell "-NoExit -Command cd python-engine; pip install -r requirements.txt; python main.py"
Start-Sleep 3
Start-Process powershell "-NoExit -Command cd node-server; npm install; node server.js"
