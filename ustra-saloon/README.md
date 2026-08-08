# USTRA — Gents Saloon (Streamlit deployment)

This folder wraps the original single-page site (`site/index.html`) so it
can be deployed on **Streamlit Community Cloud** or run with plain
`streamlit run`. The site's own HTML/CSS/JS is untouched — `app.py` just
embeds it full-bleed inside Streamlit.

```
ustra-saloon-streamlit/
├── app.py              ← Streamlit entry point
├── requirements.txt
└── site/
    ├── index.html       ← the saloon site itself (edit this for content/design changes)
    └── audio/           ← drop licensed mp3 files here (see audio/README.txt)
```

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud

1. Push this whole folder to a **GitHub repo** (public, or private if you're
   on a paid Streamlit plan). Keep the folder structure exactly as-is —
   `app.py` expects `site/index.html` to sit next to it.
2. Go to **share.streamlit.io** → **New app**.
3. Pick your repo/branch, and set **Main file path** to `app.py`.
4. Click **Deploy**. First build takes a minute or two; after that, every
   push to the branch auto-redeploys.

## About the music player

The site's `<audio>` player references placeholder file paths
(`site/audio/*.mp3`). Because Streamlit renders the page through an
iframe with no real filesystem underneath it, relative audio paths can't
resolve on their own — `app.py` handles this automatically: any real
MP3s you drop into `site/audio/` (matching the filenames listed in
`site/audio/README.txt`) get base64-inlined into the page at startup, so
playback works wherever the app is hosted. No files yet → the site just
runs in its built-in visual-only demo mode, which is what it'll do out
of the box.

## Editing content or design

All copy, styling, pricing, and layout live in `site/index.html` — it's
the same file from before, just relocated into `site/`. Edit it directly;
`app.py` doesn't need to change unless you rename files or folders.

## Other hosts

Because `app.py` only depends on `streamlit` and the Python standard
library, this also runs unmodified on Streamlit-in-a-container setups
(Docker, Hugging Face Spaces' Streamlit runtime, etc.) — just make sure
the working directory contains `app.py` and `site/` together.
