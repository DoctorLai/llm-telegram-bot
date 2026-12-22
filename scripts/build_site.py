"""Build the tutorial site from docs/ with the AdSense tag configured in docs/site.json."""

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def adsense_tag(settings: Path) -> str:
    """Return the AdSense script tag, or an empty string when ads are disabled."""
    adsense = json.loads(settings.read_text(encoding="utf-8"))["adsense"]
    if not isinstance(adsense["enabled"], bool):
        raise ValueError("docs/site.json: adsense.enabled must be true or false.")
    if not adsense["enabled"]:
        return ""
    if not re.fullmatch(r"ca-pub-[0-9]{16}", adsense["client"]):
        raise ValueError("docs/site.json: adsense.client must be ca-pub- followed by 16 digits.")
    return (
        '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
        f'?client={adsense["client"]}" crossorigin="anonymous"></script>'
    )


def build_site(root: Path) -> Path:
    """Write the page and sitemap to dist/site, which CI deploys to GitHub Pages."""
    docs = root / "docs"
    tag = adsense_tag(docs / "site.json")
    page = (docs / "index.html").read_text(encoding="utf-8")
    output = root / "dist" / "site"
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(page.replace("<!-- ADSENSE -->", tag), encoding="utf-8")
    shutil.copyfile(docs / "sitemap.xml", output / "sitemap.xml")
    return output


def main() -> None:
    """Build the site for this checkout."""
    print(f"Built {build_site(ROOT)}")


if __name__ == "__main__":
    main()
