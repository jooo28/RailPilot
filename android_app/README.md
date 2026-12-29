# Android app

Needs Android 8 or newer.

> **There is no APK to download here.** This repository holds only the source code, in `bdrailway_bot/android_app`. To use the
> app, build it yourself. The source compiles as RailPilot 1.7.0, but it has not been run on a phone. For booking,
> the website with the browser extension on a computer is recommended.

## Build it

You need a Windows computer with Python 3.12 or later and Android Studio, which brings the Android SDK and Java.
The build script uses Windows tools, so it doesn't run on Linux or macOS.

In the `bdrailway_bot` folder:

```powershell
python android_app/build_apk.py
```

It writes `RailPilot.apk` into this folder. Git ignores that file.

The first build makes your own signing key in `bdrailway_bot/android_app/build`. Keep `rail_helper_release.jks` and
`rail_helper_release.password` private and backed up. Android updates the app only if the new copy has the same key.

## Install

1. Send the `RailPilot.apk` you built to your phone and open it there.
2. Android asks to allow installing from that app. Allow it, then press **Install**.
3. Open **RailPilot** and allow notifications. Without them you won't hear that seats are held.
4. Follow [Set up a booking](../README.md#set-up-a-booking-in-the-extension-or-apps). The first time a booking is waiting, Android asks to let
   the app run in the background. Allow that too.

If the older Rail Seat Helper app is on the phone, Android won't install yours over it, because the signing key is different.
Uninstall the old app first. That erases its saved trips and sign-in.

## Use

- **Helper** is where you set up the booking. **Railway site** shows the railway page, where you enter the OTP and pay.
- The first time, the railway site asks you to agree to its terms. Read them and press **I AGREE** yourself.
- After **Get ready for opening** you can lock the phone or use other apps. The app wakes itself 10 minutes before the
  opening. Keep the phone charged and online.
- Don't force stop the app. Android then blocks its alarm until you open it again.

## If the phone stops it in the background

Some phones (Xiaomi, Oppo, Vivo, Realme, Samsung) close apps to save power. In the phone's settings for the app, set battery to **Unrestricted** and turn on **Autostart** if it is there. For an important booking, keep the
app open on the screen from 10 minutes before.
