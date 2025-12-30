@echo off
REM Script pour lancer les tests Django sur Windows
cd /d "c:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances"
call venv\Scripts\activate.bat
python manage.py test gestion.tests_new --verbosity=2
pause
