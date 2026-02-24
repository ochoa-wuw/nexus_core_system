@echo off
color 0A
title NEXUS CORE - Secure Access Terminal

echo.
echo ================================================
echo      NEXUS CORE COMPANY - ACCESS PORTAL
echo ================================================
echo.

cd /d "%~dp0"

python main.py

echo.
echo ================================================
echo SESSION TERMINATED
echo ================================================
pause