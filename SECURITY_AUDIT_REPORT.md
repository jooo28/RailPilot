# RailPilot security audit report

A self-review of the website, the link between it and the booking tools, and the repository, on 29 December 2026, done by
reading the code and running the tests named here. **It is not an outside audit or a certification.**

No open high or medium issue is known in the source.

A second review on the same day found and fixed these. They are in the source, not yet in a release:

| Severity | Found | Fixed by |
|---|---|---|
| High | While `bdrail dashboard` was running, any website open in a browser could change its settings, replace the saved railway password and plant a script in its Journey page | Requests from other websites and unknown host names are refused. Saved text is no longer put in as HTML. Security headers |
| Medium | When a live booking stopped on an unexpected error, `logs/` could receive variable values, including the railway password | Tracebacks no longer show values, and are masked |
| Low | A failed Telegram message wrote the bot token to the log | Only the status or type of the error is logged |
| Low | Bootstrap was loaded from a CDN without integrity checks | Integrity hashes |
| Low | The lowest allowed `jinja2`, `python-multipart` and `python-dotenv` had known vulnerabilities | Higher minimums |

If you used `bdrail agent` with a saved password before this fix, delete the old files in `logs/`.

## 1. Verified security controls

Each of these was checked by a test that ran, or by the check named.

**Website** (`flows.spec.ts`, `pages.spec.ts`)
- No server code, API, database, sign-in or analytics. The pages make no requests to other sites.
- Security headers are sent: Content Security Policy, no framing, `nosniff`, referrer and permissions policies.
- Passenger names and numbers are encrypted in storage with AES-GCM, with a key that page code can't export.
- No secret is needed. Both environment variables are public, and the build refuses an agent address that isn't on this
  computer.
- `npm audit`: 0 known vulnerabilities. `pip-audit` on the agent's installed packages: 0 known vulnerabilities.

**Extension link** (`web-link.test.js`, `web_e2e.py`)
- No website is connected at first. The person connects one exact address from inside the extension.
- Every message is checked in the background: exact address, main frame, extension ID and a fixed list of commands.
- No command reads or saves the password. The website sees only whether one is saved, and a masked phone number.
- Settings are rebuilt from known values. A website can't replace a running booking. Disconnecting cuts it off at once.
- The redesign and new name changed no permission: `manifest.json` differs only in names and description.

**Local agent** (`test_agent.py`, `test_agent_browser.py`)
- Listens on `127.0.0.1` only and checks the `Host` header, which stops DNS rebinding.
- Answers only addresses given with `--allow-origin`. Wildcards are refused.
- Pairing uses a random 8-digit code that works once, lasts 10 minutes and locks after 5 wrong tries. The token is kept in
  memory as a hash and replaced by the next pairing.
- Bodies are limited to 16 KB. Errors don't repeat the input. Phone numbers are masked.
- Live searches are at least 10 seconds apart, with a pause of 2 minutes or more when the railway asks to slow down.

**Simulation dashboard** (`test_web.py`, `test_logging.py`)
- Changes are accepted only from the dashboard's own pages, and only under an IP address or `localhost`.

**Booking rules**
- The tools stop at a security check until a person clears it, and never enter an OTP or pay.
- `confirm_booking` is never called for the website. Simulated results are marked in the data itself.

**Repository**
- Tracked files were searched for private keys, tokens, passwords, email addresses, `.env` files, databases and logs. Only
  made-up test values and the empty `.env.example` templates were found.

## 2. Accepted risks

| Risk | Why, and what limits it |
|---|---|
| The policy allows inline scripts | Static pages can't carry a one-time code per visit. No user text is put in as HTML |
| A connected website could start or stop bookings if it were taken over | It can't see the password or pay. The person can disconnect it |
| Someone using the same browser profile can open the passenger list | Encryption protects the stored files, not an unlocked browser |
| Someone using the same computer account can recover the extension's saved password | Explained in the README. Leaving it blank is supported |
| A program on the same computer can fake an allowed address | It still needs the pairing code or token |
| The simulation dashboard has no sign-in, and its policy allows inline scripts | Other websites are refused. Keep its default address, `127.0.0.1`: with `--host`, anyone on the network can use it |
| The lowest allowed `cryptography` and `starlette` have known vulnerabilities | A new install gets current versions, which had none on 29 December 2026 |

## 3. Unverified assumptions

- **The railway site still works as it did on 12 December 2026.** The rules above were tested on a copy of its structure.
- **Chrome's own permission question works as documented.** Tests start with the permission given.
- **Vercel sends the headers set in `next.config.ts`.** They were checked on a local production server.
- **Brave and Edge treat the extension as Chromium does.** Only Chromium was run.
- **The railway allows this kind of help.** Its terms were not reviewed. Each person decides for their own account.

## 4. Remaining limitations

- No outside penetration test, fuzzing or code scanning service was used.
- The finished 1.6.0 APK and EXE were not inspected. The EXE is unsigned. Rebuilding the APK as an update needs its
  original signing key, which isn't in this repository.
- The extension is loaded by hand, so it gets no store review and no automatic updates.
- A computer that is already compromised defeats all of this.
- Dependency results are for one day. Run `npm audit` again before each release.
