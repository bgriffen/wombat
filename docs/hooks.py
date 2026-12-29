"""Keep the notebook pages light.

The notebooks contain interactive maps (up to 40 MB each) and a copy of plotly.js.
When the site is built, these are moved into files of their own: a map is only
fetched when a reader asks for it, and plotly.js is shared between pages.
The notebooks themselves are not changed.
"""

import gzip
import hashlib
import html
import os
import re
from importlib.util import find_spec
from pathlib import Path

# Vercel installs packages into a folder where Jupyter does not look for its templates
_templates = Path(find_spec("nbconvert").origin).parents[1] / "share" / "jupyter"
if _templates.is_dir():
    os.environ.setdefault("JUPYTER_PATH", str(_templates))

LIMIT = 200_000  # characters; anything smaller stays in the page

IFRAME = re.compile(r'<iframe\b[^>]*?\bsrcdoc="([^"]*)"[^>]*></iframe>')
SCRIPT = re.compile(r'<script type="text/javascript">(.*?)</script>', re.S)


def _save(text, folder, suffix, config):
    data = text.encode("utf-8")
    name = hashlib.sha256(data).hexdigest()[:16] + suffix
    path = Path(config["site_dir"], "assets", folder, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return f"/assets/{folder}/{name}", len(gzip.compress(data, 6)) / 1e6


def on_post_page(output, page, config):
    def map_button(match):
        if len(match[1]) < LIMIT:
            return match[0]
        url, size = _save(html.unescape(match[1]), "maps", ".html", config)
        return (
            f'<div class="map-embed"><a class="md-button" href="{url}" target="_blank" '
            f'data-map>Load interactive map ({size:.1f} MB)</a></div>'
        )

    def script_file(match):
        if len(match[1]) < LIMIT:
            return match[0]
        url, _ = _save(match[1], "scripts", ".js", config)
        return f'<script type="text/javascript" src="{url}"></script>'

    return SCRIPT.sub(script_file, IFRAME.sub(map_button, output))
