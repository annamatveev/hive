# Stops Hive and removes it from login (Windows). Your TASKS.md files and ~/.hive are untouched.
$startup = [Environment]::GetFolderPath("Startup")
Remove-Item -Force -ErrorAction SilentlyContinue "$startup\Hive.cmd"
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like "*hive*server.py*" } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Write-Host "Stopped."
