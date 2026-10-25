@echo off
chcp 65001 >nul
title سالن و آکادمی تخصصی زیبایی سوگند (Gloss Dream)
cls
echo =========================================================================
echo    🌸 سالن و آکادمی تخصصی زیبایی سوگند (Gloss Dream Beauty & Academy) 🌸
echo    فرانت‌اند تجاری و فوق‌پیشرفته - ۲۷ صفحه پیکسل‌به‌پیکسل و بدون خطا
echo =========================================================================
echo.
echo  گزینه‌های اجرا:
echo    [1] باز کردن مستقیم در مرورگر (بدون نیاز به سرور)
echo    [2] اجرای سرور توسعه فوق‌سریع Vite (npm run dev)
echo    [3] اجرای سرور نسخه کامپایل‌شده تجاری (npm run preview)
echo    [4] بیلد مجدد پروژه تجاری (npm run build)
echo.
set /p choice="لطفاً شماره گزینه مورد نظر را وارد کنید (پیش‌فرض 1): "

cd /d "%~dp0frontend"

if "%choice%"=="2" (
    echo در حال اجرای سرور توسعه Vite...
    call npm.cmd run dev
) else if "%choice%"=="3" (
    echo در حال اجرای سرور نسخه بیلد شده...
    call npm.cmd run preview
) else if "%choice%"=="4" (
    echo در حال کامپایل پروژه...
    call npm.cmd run build
    pause
) else (
    echo در حال باز کردن صفحه اصلی در مرورگر پیش‌فرض...
    start "" "index.html"
)
