# Stops Hive and removes it from login (Windows). Your TASKS.md files and ~/.hive are untouched.
$startup = [Environment]::GetFolderPath("Startup")
Remove-Item -Force -ErrorAction SilentlyContinue "$startup\Hive.cmd"
$server = Join-Path $PSScriptRoot "server.py"   # stop only this copy's server
Get-CimInstance Win32_Process -Filter "Name LIKE 'python%'" | Where-Object { $_.CommandLine -like "*`"$server`"*" } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Write-Host "Stopped."
