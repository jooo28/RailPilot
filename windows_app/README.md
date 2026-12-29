# Windows app

Opens the booking tool in its own window. It needs Microsoft Edge, which comes with Windows, or Brave.

> **There is no EXE to download here.** This repository holds only the source code, in `bdrailway_bot/windows_app`. To use the
> app, build it yourself. The source compiles, but the RailPilot app has not been run on Windows. For booking, the
> website with the browser extension is recommended.

## Build it

You need a Windows computer with Python 3.12 or later. The script uses the C# compiler that comes with Windows.

In the `bdrailway_bot` folder:

```powershell
python windows_app/build_windows_exe.py
```

It writes `RailPilot.exe` into this folder. Git ignores that file.

## Start it

1. Double-click the `RailPilot.exe` you built. You can copy it anywhere, and it needs no installing.
2. If Windows says it protected your PC, that is because the file isn't signed by a known company.
   Press **More info**, then **Run anyway**, only if this is the copy you built.
3. Follow [Set up a booking](../README.md#set-up-a-booking-in-the-extension-or-apps).

## Before the opening

- Leave the app's windows open and the PC plugged in. It keeps the PC awake overnight once a booking is ready,
  but closing a laptop's lid can still put it to sleep.
- In Windows **Settings > System > Notifications**, allow notifications for Edge (or Brave) and turn off Do not disturb.

## Good to know

- It uses its own browser profile, separate from your normal Edge, so you sign in to the railway site once inside the app.
- Your trips and saved sign-in are kept in `%LOCALAPPDATA%\RailSeatHelper`. Delete that folder to remove everything.
- To update, close the app, build it again and replace the `.exe`. Your settings stay.
