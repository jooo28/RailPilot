# Changelog

## 1.0.1 (30 December 2026)

Security fixes, a fix for a date entry crash, and corrected guides. The extension is still 1.7.0, with no changes.

### Security
- The simulation dashboard refuses requests from other websites and unknown host names, no longer puts saved text in as
  HTML, sends security headers and checks the files it loads from a CDN.
- Log files no longer receive variable values from tracebacks, or the Telegram bot token.
- The website's policy also blocks inline event handlers, frames and workers.
- Higher minimum versions of `jinja2`, `python-multipart` and `python-dotenv`.
- The simulation dashboard warns when `--host` opens it to other computers, because it has no sign-in.

If you used `bdrail agent` with a saved password before this version, delete the old files in `logs/`.

### Fixed
- Typing a year of more than four digits, or emptying the time tickets open, made most app pages stop working until the
  site's saved data was cleared. The Connect page and its extension download went with them. Bad values that were already
  saved are now repaired when the app opens.

### Documentation
- Removed mentions of finished Android and Windows files, which the repository doesn't have.
- Added how to go back to an earlier version of the website or the code, and the latest test results.

### Not verified
- **Real booking:** nothing was tested on the live railway site, including sign-in, holding seats, OTP, CAPTCHA and payment.
  Searching for and holding seats were tested only on a copy of the site's structure from 12 December 2026.
- **Android app:** not built for this version, and not run on a phone. Only its source is included.
- **Windows app:** its source compiles, but the app was not started. Only its source is included.
- **Browsers:** only Chromium was tested. Chrome's own permission question, Brave, Edge, Firefox and Safari were not.

[TEST_REPORT.md](TEST_REPORT.md) lists what was tested.

## 1.0.0 (29 December 2026)

First release as **RailPilot**. Before this, the project was called Rail Seat Helper.

### Added
- A website in English and বাংলা: landing page, dashboard, trip planner, seat map, booking view, passengers, history,
  notifications, settings, connection page and practice mode.
- A train graph of every train on a route.
- Extension 1.7.0 can connect to one website the person approves.
- `bdrail agent`, a local agent the website can use instead of the extension.
- Guides for deployment, architecture, security, testing and limitations.

### Changed
- New name, logo, tagline, colours and type in the website, extension, agent, simulation dashboard and app sources.
- The extension's window has a new design and order. The trip comes first, and the start button stays in view.
- Extension zips are now `RailPilot-<browser>.zip`.
- `bdrail desktop` opens `RailPilot.exe`, or `RailSeatHelper.exe` if that is what's there.

### Extension permissions
New in 1.7.0: `activeTab`, `scripting`, and optional access to the one website being connected.

### Not changed
- How seats are searched for and held. OTP and payment stay with the person.
- Internal names that saved data and installed copies depend on. They are listed in [ARCHITECTURE.md](ARCHITECTURE.md).

### Not included
- Finished Android and Windows files. The repository has only their source.
