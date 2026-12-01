# site/

The project page and browser installer, published to GitHub Pages from the `gh-pages` branch.

    git clone https://github.com/charlesvestal/fm1-base /tmp/fm1-base   # its web installer (MPL-2.0)
    python3 site/make_pages.py /tmp/fm1-base prebuilt/fm1rack-u65/fm1rack-u65.fwsc update-65 /tmp/pages
    # then commit the contents of /tmp/pages to the gh-pages branch

`index.html` is the front page (its `{{VERSION}}`, `{{PKG}}`, `{{SHA256}}`, `{{PRODUCT}}` and `{{BYTES}}` are filled in), `site.json` the name, repo and folders to copy, `img/` the front page's pictures.
