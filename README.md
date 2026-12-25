# Burlington Brotherhood website (homepage draft)

Open `index.html` in Chrome while online. It is one page; the logos are inside it.

## Files
- `index.html`: the full draft, for viewing on your computer. It is not uploaded to GitHub.
- `public/index.html`: the version that goes online. It leaves out the watermarked festival photos until the photographer agrees, and asks search engines not to list it.
- `source/`: the parts it is built from. `after.html` holds the sections below the scroll story, `after.css` most colors and layout, `keys.js` the 3D gold keys. `build.py` holds the header, the story text, the menu and the scene colors. `laocoon-template.html` is the original GetLayers template (Laocoon).
- `logo/`: the logo files. To use steel instead of gold in the footer, change `FINISH` in `build.py`.
- `LAUNCH-CHECKLIST.md` and `photo-sources.md`: private notes, kept on your computer only.

## Make a change
Edit a file in `source/`, then run `python source/build.py` (Python 3.10 or newer, nothing to install). It overwrites both pages, so make edits in `source/`. Push `public/index.html` to GitHub's `main` branch and Render publishes it.
