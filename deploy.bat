@echo off
echo ============================================
echo     PORTFOLIO DEPLOY SCRIPT
echo ============================================

echo.
echo [1/5] Collecting static files...
call python manage.py collectstatic --noinput

echo.
echo [2/5] Exporting static site...
call python manage.py distill-local docs --force

echo.
echo [3/5] Copying media files...
call python copy_media.py

echo.
echo [4/5] Git add dan commit...
call git add .
call git commit -m "deploy: update portfolio"

echo.
echo [5/5] Push ke GitHub...
call git push origin main

echo.
echo ============================================
echo     DEPLOY SELESAI!
echo ============================================
pause