@echo off
rem Lanzador Windows para sc astur citprev (delega en el .ps1 de esta carpeta)
setlocal
powershell -ExecutionPolicy Bypass -File "%~dp0sc-astur-citprev.ps1" %*
exit /b %ERRORLEVEL%
