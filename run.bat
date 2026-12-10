@echo off
chcp 65001 >nul
title سالن و آکادمی تخصصی زیبایی سوگند (Gloss Dream Full-Stack)
cls
echo =========================================================================
echo    🌸 سالن و آکادمی تخصصی زیبایی سوگند (Gloss Dream Beauty & Academy) 🌸
echo    پلتفرم یکپارچه Full-Stack (PostgreSQL + Fastify v5 + Vite 42 Pages)
echo =========================================================================
echo.
echo  گزینه‌های اجرا:
echo    [1] باز کردن مستقیم فرانت‌اند در مرورگر (حالت آفلاین)
echo    [2] اجرای سرور توسعه فرانت‌اند Vite (http://localhost:3000)
echo    [3] اجرای سرور نسخه کامپایل‌شده فرانت‌اند (npm run preview)
echo    [4] بیلد کامل پروژه (Frontend + Backend)
echo    [5] اجرای یکپارچه Full-Stack (PostgreSQL Docker + Backend :4000 + Vite :3000)
echo.
set /p choice="لطفاً شماره گزینه مورد نظر را وارد کنید (پیش‌فرض 5): "
if "%choice%"=="" set choice=5

if "%choice%"=="1" (
    cd /d "%~dp0frontend"
    echo در حال باز کردن صفحه اصلی در مرورگر پیش‌فرض...
    start "" "index.html"
    goto :eof
)

if "%choice%"=="2" (
    cd /d "%~dp0frontend"
    echo در حال اجرای سرور توسعه Vite روی پورت ۳۰۰۰...
    call npm.cmd run dev
    goto :eof
)

if "%choice%"=="3" (
    cd /d "%~dp0frontend"
    echo در حال اجرای سرور نسخه بیلد شده فرانت‌اند...
    call npm.cmd run preview
    goto :eof
)

if "%choice%"=="4" (
    echo [1/2] در حال بیلد فرانت‌اند...
    cd /d "%~dp0frontend"
    call npm.cmd run build
    echo [2/2] در حال بیلد بک‌اند TypeScript...
    cd /d "%~dp0backend"
    call npm.cmd run build
    pause
    goto :eof
)

echo.
echo [1/4] راه‌اندازی دیتابیس PostgreSQL از طریق Docker Compose...
cd /d "%~dp0"
docker compose up -d postgres
if errorlevel 1 (
    echo خطا در اجرای Docker Compose! لطفاً از روشن بودن Docker Desktop اطمینان حاصل کنید.
    pause
    goto :eof
)

echo [2/4] اعمال مایگریشن‌های Prisma و سید داده‌های اولیه...
cd /d "%~dp0backend"
call npx.cmd prisma migrate deploy
call npx.cmd prisma db seed

echo [3/4] اجرای سرور API بک‌اند Fastify روی http://localhost:4000 ...
start "Sogand Backend API (Port 4000)" cmd /k "cd /d ""%~dp0backend"" && npm.cmd run dev"

echo [4/4] اجرای سرور فرانت‌اند Vite روی http://localhost:3000 (دارای Proxy به :4000)...
cd /d "%~dp0frontend"
call npm.cmd run dev
