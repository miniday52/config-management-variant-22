@echo off
setlocal
set "PYTHONPATH=%~dp0src"
python -m uvm22 %*
exit /b %errorlevel%
