Drop your own LICENSED mp3 files here, using these exact filenames
(or edit the PLAYLIST array near the top of the <script> block in
../index.html to point at whatever names you use instead):

  01-tujhe-dekha-toh.mp3
  02-pehla-nasha.mp3
  03-chura-ke-dil-mera.mp3
  04-tip-tip-barsa-paani.mp3
  05-didi-tera-devar-deewana.mp3

app.py automatically detects any of these files at startup and inlines
them as base64 so playback works once deployed on Streamlit — you don't
need to change any code, just add the files and rerun/redeploy the app.

Until real files are added, the site runs fine in its built-in
visual-only demo mode (reels spin, controls work, no live audio).
