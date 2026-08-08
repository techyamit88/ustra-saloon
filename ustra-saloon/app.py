"""
USTRA — Gents Saloon
A thin Streamlit wrapper around the static HTML/CSS/JS site so it can be
deployed on Streamlit Community Cloud (or run locally with `streamlit run`).

The site itself is untouched — all the design/behavior work lives in
site/index.html. This file's only job is to embed that page full-bleed
inside Streamlit and (optionally) inline any real MP3s you drop into
site/audio/ so playback works once deployed.

Run locally:
    pip install -r requirements.txt
    streamlit run app.py
"""

import base64
import mimetypes
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="USTRA — Gents Saloon", page_icon="✂️", layout="wide")

# ---------------------------------------------------------------------------
# Strip Streamlit's own chrome (menu, header, footer, default padding) so
# the saloon page can render truly full-bleed, and force the embedded
# iframe to fill the whole browser viewport instead of a boxed-in widget.
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
        #MainMenu, header[data-testid="stHeader"], footer {visibility: hidden; height: 0;}
        .block-container {padding: 0 !important; margin: 0 !important; max-width: 100% !important;}
        iframe {position: fixed; inset: 0; width: 100vw; height: 100vh; border: none;}
    </style>
    """,
    unsafe_allow_html=True,
)

APP_DIR = Path(__file__).parent
SITE_HTML = APP_DIR / "site" / "index.html"
AUDIO_DIR = APP_DIR / "site" / "audio"


def inline_local_audio(html: str) -> str:
    """
    Streamlit's components.html() renders the page via an iframe `srcdoc`,
    which has no real filesystem underneath it — so relative paths like
    audio/01-tujhe-dekha-toh.mp3 can't resolve, on any host.

    If you've dropped real, licensed MP3 files into site/audio/ (matching
    the filenames referenced in site/index.html's PLAYLIST array), this
    swaps each reference for a base64 data: URI so playback works
    regardless of where the app is deployed. Until you add real files,
    the site's own JS quietly falls back to its visual-only demo mode —
    nothing breaks either way.
    """
    if not AUDIO_DIR.exists():
        return html
    for audio_file in AUDIO_DIR.glob("*"):
        rel_path = f"audio/{audio_file.name}"
        if rel_path not in html:
            continue
        mime = mimetypes.guess_type(audio_file.name)[0] or "audio/mpeg"
        b64 = base64.b64encode(audio_file.read_bytes()).decode("ascii")
        html = html.replace(rel_path, f"data:{mime};base64,{b64}")
    return html


html = SITE_HTML.read_text(encoding="utf-8")
html = inline_local_audio(html)

components.html(html, height=1000, scrolling=True)
