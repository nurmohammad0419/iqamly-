# Iqamly

Free step-by-step guides for expats in Saudi Arabia — Absher, Qiwa, iqama, bills — in their own language.
Live site: https://iqamly.com (after Cloudflare is connected)

## How it works

- `src/i18n/en.json` – all words of the site for one language
- `src/guides/en/*.json` – one file per guide (title, steps, problems, source)
- `static/` – style, script, logo (copied as they are)
- `build.py` – builds the finished website into `site/`
- `site/` – the finished website that Cloudflare publishes (`wrangler.jsonc`)

## Change or add something

1. Edit a file in `src/` (or add a new guide file, copying an existing one).
2. Run `python3 build.py`
3. Commit and push. Cloudflare publishes the new `site/` automatically.

A guide with `"verified": false` shows an orange "being checked" note. After you check every step
in the real app (with screenshots), set `"verified": true` and add `"last_checked": "2026-12-01"`.

## Add a language

Copy `src/i18n/en.json` to e.g. `bn.json` and translate it, copy `src/guides/en/` to `src/guides/bn/`
and translate, add `"bn"` to `LANGS` in `build.py`, then build.

## Visitor counts and feedback

- **Visit counts:** Cloudflare dashboard → Web Analytics → add the site, copy the `token` from the snippet,
  paste it into `CF_ANALYTICS_TOKEN` in `build.py`, build and push.
- **"Did this guide help you?"** answers are saved by `worker/index.js` in a D1 database (`iqamly-db`).
  Set a secret named `ADMIN_KEY` in Cloudflare (Workers → iqamly-site → Settings → Variables and Secrets),
  then open `https://iqamly.com/api/stats?key=YOUR_KEY` to see the answers per guide and the latest notes.

## Rules

- Never ask users for passwords, OTP or Nafath codes. Never do government tasks for them.
- Only official sources. Iqamly is independent and not a government service.
