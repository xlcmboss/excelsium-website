# excelsium.tech

Excelsium company website. Static, no build step: `index.html` plus `img/`, served by GitHub Pages at https://excelsium.tech (see `CNAME`).

Brand assets come from the private excelsium-brand repo.

## Cache busting

After changing CSS or an image, run `python3 tools/stamp.py`. It adds a content-hash `?v=` to every local CSS and image link, so browsers fetch the new file instead of a cached copy.
