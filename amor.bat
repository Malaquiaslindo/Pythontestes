@echo off
title Mensagem Especial
color 0A

:inicio
powershell -command "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.MessageBox]::Show('eu te quero bb', 'Mensagem')"
timeout /t 2 /nobreak >nul
goto inicio