# Starts Hive at http://localhost:8765 now and at every login (Windows). Untested on real Windows so far.
# Run: powershell -ExecutionPolicy Bypass -File install.ps1     Undo: uninstall.ps1
$ErrorActionPreference = "Stop"
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$py = Get-Command pythonw -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python -ErrorAction SilentlyContinue }
if (-not $py) { Write-Host "Python 3 not found. Install it from python.org, then run this again."; exit 1 }
$pyw = $py.Source -replace "python\.exe$", "pythonw.exe"
if (-not (Test-Path $pyw)) { $pyw = $py.Source }
New-Item -ItemType Directory -Force -Path "$HOME\.hive" | Out-Null
$startup = [Environment]::GetFolderPath("Startup")
$cmd = "@echo off`r`nstart `"`" `"$pyw`" `"$dir\server.py`"`r`n"
Set-Content -Path "$startup\Hive.cmd" -Value $cmd -Encoding ASCII
Start-Process -FilePath $pyw -ArgumentList "`"$dir\server.py`"" -WindowStyle Hidden
Start-Sleep -Seconds 1
Start-Process "http://localhost:8765"
Write-Host "Hive is running at http://localhost:8765 (starts at login)."
