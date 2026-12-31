# Iqamly

Free step-by-step guides and calculators for expat workers in Saudi Arabia (Absher, Qiwa, iqama, bills), in their own language. Readers are workers on a phone, often reading in their second language: write for them.

## Hard rules

These protect readers who act on what the site says. They outrank any other request.

- Send readers only to official channels: `*.gov.sa` sites, the official app, the embassy, a licensed bank or app. Every guide's `source` is the official page it was checked against.
- Readers type their passwords, OTP and Nafath codes only into the official app. The site never asks for them, never collects personal data, and never does a government task on a reader's behalf.
- Iqamly is independent: present it as a helper, never as a government service. Step pictures are drawings (`gen_art.py`) or the owner's own screenshots, without government logos or anyone's personal data.
- A fee, rate, or rule is dated: it carries the date it was checked, and the page says where to confirm it.

## Ask the owner first

Get the owner's clear yes before you do any of these. Say exactly what will change or be deleted, then wait for the answer.

- Delete anything: a guide, tool, news item, photo, text, page or file.
- Merge two guides or pages into one.
- Make a big change to the site: design, menu, home page, a new feature, settings, or many pages at once.

If the owner asks for something to be deleted, that is the permission for that thing only. Ask again before deleting anything extra along with it.

No need to ask, once all checks pass: adding a guide, photo or information the owner sent, and correcting a wrong fact or spelling.

## Workflow

`src/` (content) → `python3 build.py` → `site/` (the built site, committed). Push to `main` deploys to Cloudflare (`.github/workflows/deploy.yml` rebuilds first).

- Edit `src/`, `static/`, or the Python builders; `site/` is output. Commit `src/` and the rebuilt `site/` together.
- Done = `python3 build.py` runs clean, `node --test tests/*.test.js` is green, and `git status` shows only the `site/` files you expect to change.
- Work on a branch; `main` is live.

## Guides

One JSON file per guide per language: `src/guides/<lang>/<slug>.json`. Copy a `"verified": true` guide (e.g. `src/guides/en/check-huroob.json`) as the template.

- A step is a string or `{"text": ..., "img": "<slug>/<n>.webp"}` (image under `static/guides/`). Show on-screen labels in English with the Arabic in brackets, as the app shows them: "Residence Number" (رقم الإقامة).
- Reuse screens that are already there: before drawing or asking for a common screen (login, SMS code, home), look in `static/guides/absher-common/` and the other guides' folders and point `img` at that file. Put a new screen that several Absher guides share in `absher-common/`.
- `"verified": false` shows an orange "being checked" note. Set `"verified": true` and `"last_checked": "YYYY-MM-DD"` only after a person has walked every step in the real app or site.
- A new guide also goes into a category in `CATS` in `build.py`, or it lands on no index page.
- Languages: `en` and `bn` are full (`LANGS`). `hi` and `ur` are light: only `LIGHT_GUIDES` plus their country guides (`LIGHT` in `build.py`). A guide added in `en` also needs its `bn` file, except a country guide (`INDIA_GUIDES`, `PAK_GUIDES`), which lives in `en` plus that country's language only.

## Where text lives

- Interface words: `src/i18n/<lang>.json`.
- The newer tools and reference pages keep their own per-language text in a `TX`/`P` dict inside `tools_daily.py`, `tools_new.py` and `refpages.py`, not in `src/i18n/`.
- News: `src/news/<lang>/*.json`, also published from the private `/studio` page.

## Calculators

The Labor Law formulas (end-of-service Art. 84/85, overtime Art. 107, leave salary Art. 109) live in `static/assets/calc.js` as pure functions, covered by `tests/calc.test.js`. Change a formula there, test-first: name the article in the test and work the expected value by hand from the law. The pages only read inputs and print results. The other calculators (dependent fee, zakat, visa/iqama cost) still compute inline in `tools_daily.py` and `tools_new.py`.

## Gotchas

- A new file in `static/assets/` that pages load must be added to the `ASSET_V` list in `build.py`, or returning visitors keep the cached old copy.
- Sitemap `<lastmod>` comes from git history, so a shallow clone gives different dates than CI (`fetch-depth: 0`).
- Bangla text in generated images needs Pillow built with raqm.
- `worker/` is the Cloudflare server: `/api/feedback`, `/api/request`, `/api/stats?key=` (secret `ADMIN_KEY`), rates and the `/studio` video bot. Data is in the D1 database `iqamly-db`. See `tools/VIDEO_BOT.md` for the video bot.
