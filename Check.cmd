@echo off
setlocal
if not exist "%~dp0runtime\python.exe" goto :missing_runtime
"%~dp0runtime\python.exe" -E -s -B -X utf8 -c "import encodings"
if errorlevel 1 goto :missing_runtime
"%~dp0runtime\python.exe" -E -s -B -X utf8 -u "%~dp0check_portable.py"
set "rhino_ocr_status=%errorlevel%"
pause
exit /b %rhino_ocr_status%

:missing_runtime
echo Bundled Python cannot start: "%~dp0runtime\python.exe"
echo Reinstall the complete local Rhino 3D OCR .yak package.
pause
exit /b 1
