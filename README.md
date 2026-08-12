# IraniPass API

## اجرای دائمی روی Windows Server

برای نصب اجرای خودکار، PowerShell را با دسترسی Administrator باز کنید و اجرا کنید:

```powershell
Set-Location D:\Applications\IraniPass\IraniPass
.\install_autostart.ps1
```

این Task با حساب محلی کم‌اختیار `IraniPassSvc` در زمان روشن‌شدن ویندوز اجرا
می‌شود. این حساب فقط دسترسی خواندن/نوشتن به دیتابیس پروژه و مسیرهای runtime
دارد. اگر Uvicorn متوقف شود، `run_server.ps1` بعد از ۵ ثانیه آن را دوباره اجرا
می‌کند. خروجی‌ها در پوشه `logs` ذخیره می‌شوند.

بررسی وضعیت و سلامت API:

```powershell
.\autostart_status.ps1
```

حذف اجرای خودکار (در PowerShell با دسترسی Administrator):

```powershell
.\uninstall_autostart.ps1
```
