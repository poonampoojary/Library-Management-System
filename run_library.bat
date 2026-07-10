@echo off
echo ======================================================
echo STOP! DO NOT CLOSE THIS WINDOW.
echo The Library System is starting...
echo ======================================================

:: Open the browser immediately
start http://127.0.0.1:5000/admin

:: Run the server
python library.py

pause
