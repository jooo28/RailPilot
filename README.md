<div align="center">

<img src="extension/icons/128.png" width="96" height="96" alt="RailPilot logo">

# RailPilot

**Your Journey. Your Control.**

A railway journey planner and booking assistant for Bangladesh Railway passengers, in English and বাংলা.

![Next.js 16](https://img.shields.io/badge/Next.js-16-0f1531)
![TypeScript](https://img.shields.io/badge/TypeScript-5-2142d6)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-2142d6)
![Chrome extension Manifest V3](https://img.shields.io/badge/Extension-Manifest%20V3-2142d6)
![Status: not yet tested on the live railway site](https://img.shields.io/badge/Live%20railway%20site-not%20yet%20tested-e8431c)

[Get started](#getting-started) · [How booking works](#what-happens-during-a-booking) · [Deploy](#deploy-the-website-to-vercel) · [Limitations](#known-limitations)

</div>

![RailPilot landing page with a chart of every train between Dhaka and Chattogram](docs/screenshots/landing.webp)

> [!IMPORTANT]
> RailPilot is **unofficial** and is not connected with Bangladesh Railway. It can't guarantee a ticket. It has been tested
> on a copy of the railway site's structure, **not on the live site**. You always enter the OTP and pay yourself.

> **বাংলায়:** RailPilot বাংলাদেশ রেলওয়ের যাত্রা পরিকল্পনা ও টিকিট বুকিংয়ে সাহায্য করে। আগেই ট্রেন ও আসন বেছে রাখুন। টিকিট ছাড়লে এটি আপনার নিজের
> ব্রাউজারে আসন খোঁজে ও ধরে রাখার চেষ্টা করে। ওটিপি দেওয়া ও টাকা পরিশোধ সব সময় আপনি নিজেই করেন। এটি সরকারি অ্যাপ নয়, আর টিকিট পাওয়ার নিশ্চয়তা দেয় না।

<details>
<summary><strong>Table of contents</strong></summary>

- [What is RailPilot?](#what-is-railpilot)
- [Project status](#project-status)
- [Features](#features)
- [Screenshots](#screenshots)
- [Getting started](#getting-started)
- [Prepare for a journey](#prepare-for-a-journey)
- [What happens during a booking](#what-happens-during-a-booking)
- [Architecture](#architecture)
- [Deploy the website to Vercel](#deploy-the-website-to-vercel)
- [Testing](#testing)
- [Known limitations](#known-limitations)
- [Security and privacy](#security-and-privacy)
- [Technology](#technology)
- [Contributing](#contributing)
- [Credits, licence and disclaimer](#credits-licence-and-disclaimer)

</details>

## What is RailPilot?

RailPilot helps you plan a train journey in Bangladesh and be ready when its tickets go on sale.

**The problem.** Tickets on [eticket.railway.gov.bd](https://eticket.railway.gov.bd) open ten days before the journey, usually at
8:00 AM or 2:00 PM. Popular trains can sell out soon after. In those minutes you have to search, compare trains, open coaches and
pick seats while many other people do the same.

**How it helps.** You make the decisions beforehand: trains, classes, seats and backups, in the order you want them. At the opening,
a tool on your own computer searches, tries to hold those seats and calls you back to pay.

**Three parts work together:**

| Part | Where it runs | What it does |
|---|---|---|
| **Website** | Any browser | Planning, seat choices, progress and practice. It never signs in to the railway or contacts it |
| **Browser extension** (recommended) | Chrome, Brave or Edge on your computer | Reads seat plans, searches at the opening and holds seats on the railway site |
| **Python agent** (alternative) | A terminal on your computer | Does the search and hold in its own browser window |

You need the extension **or** the agent for a real booking, never both at once. Two tools can sign each other out.

## Project status

| Part | Status |
|---|---|
| Website 1.0.1 | Feature-complete and live at [raillpilot.vercel.app](https://raillpilot.vercel.app). Tested locally and on the live site |
| Browser extension 1.7.0 | Tested on a copy of the railway site. Not verified on the live site |
| Python agent | Prototype for people comfortable with a terminal. Tested the same way |
| Android and Windows **source** | Carries the RailPilot name. Compiles, but has not been run on a device |
| Android and Windows **ready-made files** | None. This repository has no APK or EXE to download. You can [build the apps yourself](#android-and-windows-apps) |

## Features

| Feature | What you get |
|---|---|
| **Train explorer and timetable** | 164 trains and 269 stations, searchable in English or Bangla. See times, journey length, stops and off days in the trip planner |
| **Train graph** | Every train on your route drawn as a line across the day. The steeper the line, the faster the train |
| **Trip planning** | A two-week calendar shows which dates are on sale. Choose trains and classes in order of preference |
| **Coach and seat selection** | A coach plan seen from above. The extension can read the real layout from the railway site |
| **Backup seats** | Choose extra seats in order. If your first choices are gone, the backups come next, then the nearest free seats |
| **Booking assistance and alerts** | Countdown, live steps, an activity log, a stop button and an alert when it is time to pay |
| **Other ways when sold out** | Checks longer tickets and two joined tickets on the same trains (extension only) |
| **Practice mode** | Rehearse the whole booking with invented seats. The railway is never contacted |
| **Passengers** | Save the people you travel with, encrypted in your browser |
| **History and notifications** | Every attempt with its steps, filters and search |
| **English and বাংলা** | The whole website, including Bangla digits, dates and station names |
| **Light and dark themes** | Follows your device, or your own choice |
| **Responsive interface** | Made for phones, tablets and computers |

The timetable is a copy saved on **12 December 2026**. It is not live data, so check times with the railway before you travel.

## Screenshots

These show practice mode or example data. No real booking is pictured.

| Dashboard | Trip planner and train graph |
|---|---|
| ![Dashboard with the next trip, countdown and connections](docs/screenshots/dashboard.webp) | ![Trip planner with calendar, train graph and train list](docs/screenshots/trip.webp) |
| **Seat map** | **Booking, dark theme** |
| ![Coach plan with chosen and backup seats](docs/screenshots/seats.webp) | ![Practice booking counting down to the opening](docs/screenshots/booking-dark.webp) |

![Connect page showing the website, the booking tool and the railway site](docs/screenshots/connect.webp)

<p align="center">
  <img src="docs/screenshots/bangla-phone-home.webp" width="220" alt="Dashboard in Bangla on a phone">
  <img src="docs/screenshots/bangla-phone-seats.webp" width="220" alt="Seat map in Bangla on a phone, dark theme">
  <img src="docs/screenshots/extension-popup.webp" width="300" alt="The RailPilot extension popup">
</p>

## Getting started

**New here?** Do step 1, then try [practice mode](#4-try-practice-mode). It needs no extension, agent or railway account.

### Requirements

| To use | You need |
|---|---|
| The website on your computer | [Node.js](https://nodejs.org) 20.9 or later (22 is the version tested) |
| The extension | Chrome, Brave or Edge on a computer, based on Chromium 116 or later |
| The Python agent | [Python](https://www.python.org/downloads/) 3.12 or later, and a desktop where a browser window can open |
| A real booking | Your own Bangladesh Railway e-ticket account |

### 1. Run the website

Download the project with Git:

```bash
git clone https://github.com/jooo28/RailPilot.git
```

No Git? On GitHub press **Code**, then **Download ZIP**, and unzip it.

Open a terminal in the project folder, then install, build and start the website:

```bash
cd web
```

```bash
npm ci
```

```bash
npm run build
```

```bash
npm start
```

Open **http://localhost:3000**. Keep the terminal open while you use the site, and press `Ctrl+C` to stop it.

### 2. Connect a booking tool

Choose **one**. The extension is easier and can do more.

#### Option A: browser extension

1. Open your browser's extensions page:

   | Browser | Address | Folder to load |
   |---|---|---|
   | Chrome | `chrome://extensions` | `extension/chrome` |
   | Brave | `brave://extensions` | `extension/brave` |
   | Edge | `edge://extensions` | `extension/edge` |

2. Turn on **Developer mode**.
3. Press **Load unpacked** and choose the folder from the table. Keep that folder where it is afterwards.
4. Press the puzzle icon in the toolbar and pin **RailPilot**.
5. Open the RailPilot website, press the RailPilot icon, then **Connect this website**. Allow access when the browser asks.

The website's **Connect** page now says **The extension is connected**. To end the link, press **Disconnect** in the same popup.

> [!NOTE]
> The website's **Download from GitHub** button downloads this same project as a ZIP. Unzip it first, then load the folder.

#### Option B: Python agent

<details>
<summary><strong>Windows (PowerShell)</strong></summary>

From the project folder:

```powershell
cd bdrailway_bot
```

```powershell
python -m venv .venv
```

```powershell
.\.venv\Scripts\python.exe -m pip install -e .
```

Start it for the local website:

```powershell
.\.venv\Scripts\bdrail.exe agent --allow-origin http://localhost:3000
```

It uses Chrome, Brave or Edge if one is installed in its usual place. If none is found, install Playwright's browser first:

```powershell
.\.venv\Scripts\playwright.exe install chromium
```

</details>

<details>
<summary><strong>Linux and macOS</strong></summary>

From the project folder:

```bash
cd bdrailway_bot
```

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -e .
```

```bash
.venv/bin/playwright install chromium
```

Start it for the local website:

```bash
.venv/bin/bdrail agent --allow-origin http://localhost:3000
```

</details>

Then pair it:

1. The terminal shows an 8-digit **Pairing code**.
2. On the website open **Connect**, choose **Local agent**, type the code and press **Pair**.
3. Keep the terminal open until you have paid. Closing it also closes the agent's browser.

If the website is at another address, use that address after `--allow-origin`. The **Connect** page shows the exact command.
If your browser asks to reach devices on your local network, allow it.

**To rehearse with the agent**, put `--mock` before `agent`. Its seats are invented. On Linux or macOS:

```bash
.venv/bin/bdrail --mock agent --allow-origin http://localhost:3000
```

On Windows:

```powershell
.\.venv\Scripts\bdrail.exe --mock agent --allow-origin http://localhost:3000
```

### 3. Check the connection

The dashboard's **Connections** panel shows which tool is in use and whether it is answering. Tools you haven't chosen show
**Not in use**.

### 4. Try practice mode

1. On the landing page press **Try a practice run**, or choose **Practice mode** on the **Connect** page.
2. Choose a route, date, train and class.
3. Open **Seats**, press **Show seat plan** and pick a few seats.
4. Open **Booking** and press **Start a practice run**.

It ends with **Practice finished**. A striped notice stays on every planner page so practice can't be mistaken for a booking.

### Android and Windows apps

**There is no ready-made app to download.** This repository holds only the source code, with no APK or EXE. Most people should use the
website with the extension or agent instead.

| App | Source code | How to build it |
|---|---|---|
| Android | `bdrailway_bot/android_app/` | [Android guide](android_app/README.md). Needs a Windows computer with Android Studio |
| Windows | `bdrailway_bot/windows_app/` | [Windows guide](windows_app/README.md). Needs a Windows computer |

The source compiles, but the RailPilot apps have not been run on a phone or a Windows computer. They work by themselves and don't share
data with the website.

## Prepare for a journey

### With the website

**The day before tickets open**

1. In **Trip**, choose the stations and journey date. Check the time under **Tickets open at** for your train.
2. Press trains and classes in the order you want them. With no train chosen, any train will do.
3. Choose 1 to 4 seats and the passengers travelling with you.
4. In **Seats**, choose your seats and some backups. The extension can read the plan with **Show seat plan**. With the agent, type
   seat names such as `KA-12, KA-13`.
5. Do a practice run.

**At least 15 minutes before the opening**

1. Connect the extension or agent, and use only that one.
2. Sign in on the railway site, or save your sign-in in the extension.
3. Open **Booking** and press **Get ready for the opening**. If tickets are already on sale, the button says **Look for seats now**.
4. Test the alert if you use the extension. Keep the computer on, online and awake, with the railway tab open.
5. Have your phone ready for the OTP, and your payment method.

### Set up a booking in the extension or apps

The extension can also be used without the website. An app you built yourself has the same form.

1. Choose **From**, **To**, the **Journey date** and the time **Tickets open at**.
2. Press the trains in the order you want them, then the classes.
3. Choose how many seats, up to 4.
4. Press **Show seat plan** to see the coaches, and press the seats you want with a few backups.
5. If you like, save your railway sign-in with **Save for early login**, under **Railway sign-in**. You can also sign
   in on the railway page yourself.
6. Press **Test** beside **Alert me when it is time to pay**, and check that you see and hear it.
7. Press **Get ready for opening**, or **Look for seats now** if tickets are on sale.

## What happens during a booking

```mermaid
flowchart LR
    A[Get ready] --> B[Opening time]
    B --> C[Search]
    C --> D[Seats held]
    D --> E[You enter the OTP]
    E --> F[You pay]
    F --> G[The railway confirms]
    classDef tool fill:#2142d6,stroke:#2142d6,color:#ffffff
    classDef you fill:#e8431c,stroke:#e8431c,color:#ffffff
    classDef rail fill:#0f1531,stroke:#0f1531,color:#ffffff
    class A,B,C,D tool
    class E,F you
    class G rail
```

Blue is RailPilot, orange is you, and navy is the railway.

| RailPilot helps with | You always do |
|---|---|
| Waiting for the opening time | Choosing the trip, trains and seats |
| Signing in, only if you saved a sign-in in the tool | Signing in yourself, if you haven't saved a sign-in |
| Searching your trains and classes in order | Any CAPTCHA or "Verify you are human" check |
| Selecting your seats, then backups | Entering the OTP |
| Pressing **Continue purchase** once seats are held, if you leave that option on | Checking the details and paying |
| Alerting you and showing progress | Confirming that the ticket arrived |

- **Held is not booked.** The railway holds seats for a short time only. Pay in time, on the railway's own page.
- **Only the railway can confirm a ticket.** History says **Paid, marked by you** because it records your answer, not proof.
- **Security checks stop it.** RailPilot alerts you, waits for you to complete the check, and carries on afterwards. It doesn't get
  around CAPTCHA, OTP, sign-in, payment security or the railway's request limits.
- **Nothing can promise a seat.** Results depend on demand, your connection and the railway site.

## Architecture

```mermaid
flowchart TB
    V["Vercel or localhost<br/>serves static pages"] --> W
    subgraph PC["Your computer"]
        W["RailPilot website<br/>in a browser tab"]
        W <-->|"messages, after you connect it"| X["Browser extension"]
        W <-->|"127.0.0.1:8765, paired by code"| P["Python agent"]
    end
    X <--> R["eticket.railway.gov.bd"]
    P <--> R
```

The railway site only trusts a signed-in browser that belongs to you, so booking happens on your computer and never on a server. The
website has no server code, database or accounts. It talks to the extension, the agent and practice mode through one shared interface,
and every result is marked as live or simulated.

```text
RailPilot/
├── web/                     The website, and the only part to deploy
│   ├── src/app/             Pages, in English and Bangla
│   ├── src/components/      Interface parts, including the train graph and seat map
│   ├── src/engine/          Links to the extension, agent and practice mode
│   ├── src/i18n/            English and Bangla text
│   └── tests/               Unit and browser tests
├── extension/               The finished extension, ready to load
├── bdrailway_bot/           Source of the booking tools
│   ├── chrome_extension/    Extension source and tests
│   ├── src/bdrailway_bot/   Python tool, including the agent
│   ├── android_app/         Android source
│   ├── windows_app/         Windows source
│   └── tests/               Python tests
├── android_app/             How to build the Android app
├── windows_app/             How to build the Windows app
└── docs/screenshots/        Pictures used in this file
```

Some internal names still say `rail-seat-helper`, `bdrailway-bot` or `bdrail`. They are kept on purpose so that saved data and installed
copies keep working. More is in [ARCHITECTURE.md](ARCHITECTURE.md).

## Deploy the website to Vercel

**Vercel hosts only the website.** The extension and the Python agent always run on each person's own computer, so Vercel never signs in
to the railway or books anything.

1. Push the project to your own GitHub repository.
2. In [Vercel](https://vercel.com), choose **Add New > Project** and import it.
3. Use these settings:

   | Setting | Value |
   |---|---|
   | Framework preset | Next.js |
   | **Root directory** | **`web`** |
   | Install command | `npm ci` |
   | Build command | `npm run build` |
   | Output directory | Leave at the default |

4. Press **Deploy**.
5. Open the new address and complete a practice run. Then connect your extension to that address, or restart the agent with it after
   `--allow-origin`.

Set the root directory by hand. The framework and commands also come from [`web/vercel.json`](web/vercel.json).

Both environment variables are optional and public. Never put a secret in them:

| Variable | Use |
|---|---|
| `NEXT_PUBLIC_SITE_URL` | Your public address, for search results and link previews |
| `NEXT_PUBLIC_AGENT_URL` | Only if the agent uses another port. The default is `http://127.0.0.1:8765`, and only an address on this computer is accepted |

Custom domains, checks and going back to an earlier version are in [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md).

## Testing

Results for the current source on 29 and 30 December 2026, on Windows 11 with Chromium:

| Suite | Result |
|---|---|
| Website unit tests | 50 passed |
| Website browser tests, with accessibility rules and page widths | 92 passed |
| Python tests | 202 passed |
| Extension unit tests | 62 passed |
| Extension browser tests | 33 passed |
| Extension and website together | All 8 steps passed |

> [!WARNING]
> The booking tests use a **copy of the railway site's structure from 12 December 2026**. Signing in, holding seats, OTP, payment and
> tickets have **not** been verified on the live site.

Also not tested: the browser's own permission question when connecting the extension, Brave, Edge, Firefox and
Safari, real phones, and running the rebuilt Android and Windows apps. Details are in [TEST_REPORT.md](TEST_REPORT.md).

## Known limitations

- The website can't book by itself. Without the extension or agent it offers planning and practice only.
- Phones can plan and practise on the website, but can't book through it.
- If the railway changes its site, the booking tools may stop working until they are updated.
- The timetable is a saved copy, and the opening times shown are the usual ones.
- The extension isn't in the Chrome Web Store, so it is loaded by hand and doesn't update itself.
- The agent can't read a live seat plan before the opening, or look for other tickets when a train is sold out.
- Your data stays in one browser. There is no account, sync or backup.
- The extension's own popup is in English only.

The full list is in [FEATURES_AND_LIMITATIONS.md](FEATURES_AND_LIMITATIONS.md).

## Security and privacy

- **No RailPilot account, analytics or database.** Trips, history and settings stay in your browser.
- **Passenger details** are encrypted in your browser. Only names go to the booking tool, never phone or ID numbers.
- **Your railway password never reaches the website.** If you save it, it stays in the extension on your computer.
- **You control the connection.** The extension answers only websites you approved. The agent listens only on your computer, for the
  address you allowed, after a one-time code.

**To stay safe:**

- Don't save your password on a shared computer. Someone using your computer account could recover it.
- Connect only a website address you trust, and disconnect it when you no longer need it.
- Get the extension only from a repository you trust.
- Never share your OTP, PIN or card details. RailPilot never asks for them.
- To remove website data, use **Settings > Erase everything**. A sign-in saved in the extension is separate: remove it there with **Clear**.
- Don't post passwords, phone numbers or ID numbers in GitHub issues.

The [security report](SECURITY_AUDIT_REPORT.md) is the project's own review, not an outside audit or certification.

## Technology

| Part | Built with |
|---|---|
| Website | Next.js 16, React 19, TypeScript, Tailwind CSS 4, Motion, Zustand |
| Extension | JavaScript, Manifest V3 |
| Python agent | Python 3.12+, FastAPI, Playwright |
| Apps | Java (Android), C# (Windows) |
| Tests | Vitest, Playwright, axe, pytest, Ruff, Node.js test runner |

## Contributing

Bug reports, translations and improvements are welcome.

1. Fork the repository and create a branch.
2. Make one focused change. Update both `web/src/i18n/en.ts` and `web/src/i18n/bn.ts` when you change website text.
3. Run the checks for the part you changed.
4. Open a pull request that says what changed, why, and how you tested it. Add screenshots for visual changes.

**Website**, from `web/`:

```bash
npm run dev
```

```bash
npm run lint && npm run typecheck && npm test
```

```bash
npm run build && npm run e2e
```

The browser tests need `npx playwright install chromium` once.

**Python**, from `bdrailway_bot/`. On Windows the commands are in `.venv\Scripts\` instead of `.venv/bin/`:

```bash
.venv/bin/pip install -e ".[dev]"
```

```bash
.venv/bin/ruff check src tests && .venv/bin/python -m pytest
```

Some tests are skipped without extra setup. The website's agent tests need `BDRAIL` set to the full path of `bdrail`. The Python browser
tests need `.venv/bin/playwright install chromium`, or `CHROMIUM_PATH` set to another Chromium.

**Extension**, from `bdrailway_bot/`. Edit `chrome_extension/`, not the finished copies in `extension/`:

```bash
node --test chrome_extension/tests/*.test.js
```

```bash
.venv/bin/python chrome_extension/tools/package_browsers.py
```

The second command rebuilds `extension/`. If you changed the booking rules or timetable, also run `npm run sync-engine` in `web/`.

**Please keep these rules.** Don't add anything that gets around CAPTCHA, OTP, sign-in, payment security or request limits. Always label
simulated results. Never commit passwords, tokens or personal data.

### More documentation

| Document | About |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the parts fit together |
| [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) | Putting the website online |
| [FEATURES_AND_LIMITATIONS.md](FEATURES_AND_LIMITATIONS.md) | What it can and can't do |
| [TEST_REPORT.md](TEST_REPORT.md) and [SECURITY_AUDIT_REPORT.md](SECURITY_AUDIT_REPORT.md) | What was checked |
| [CHANGELOG.md](CHANGELOG.md) | What changed |
| [web/](web/README.md), [extension/](extension/README.md), [bdrailway_bot/](bdrailway_bot/README.md) | Guides for each part |

## Credits, licence and disclaimer

**Credits.** RailPilot is based on [Rail Seat Helper](https://github.com/zihad501501/rail-seat-helper), the original upstream project.

**Licence.** The booking tools are under the [MIT License](bdrailway_bot/LICENSE), and the website's package file also declares MIT. The
website's fonts have their own licences in [`web/src/fonts/`](web/src/fonts).

**Disclaimer.** RailPilot is an independent, unofficial project for personal use with your own railway account. It is not made, approved or
supported by Bangladesh Railway or its ticketing provider. You are responsible for following the railway's terms, checking your
journey details and paying only on the official site. The software comes without warranty, and tickets are never guaranteed.

<div align="center">

**RailPilot**: Your Journey. Your Control.

</div>
