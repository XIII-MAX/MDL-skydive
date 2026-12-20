@echo off
setlocal DisableDelayedExpansion
"%~dp0..\brain\python\python.exe" -I -B -m freefall.cli %*
