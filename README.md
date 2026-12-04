# MOT Gym — offline workout app (PWA)

Plain HTML/CSS/JS, no build step. Files: index.html, styles.css, app.js, sw.js, manifest.json, icons/.
make_icons.py regenerates the icons (python3 make_icons.py).

Data stays on the device. The first launch is a short setup screen; starter
templates (Strength week + MOT Full Body) are optional. Import a backup from
Settings to restore an existing log.

## Hosting
Any static HTTPS host works. Upload the folder contents as-is (relative paths,
works in a sub-folder such as `/gym/`):
- GitHub Pages: repo root, Settings > Pages > Deploy from branch (main, /root).
  The app is served from the repo root; a project site under `/gym/` works because paths are relative.
- Netlify Drop / Cloudflare Pages: drag the folder in.
When files change, bump CACHE in sw.js so phones pick up the update.

## Local test
python3 -m http.server 8765  →  http://localhost:8765
