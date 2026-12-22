import json
import re
import shutil
from xml.etree import ElementTree

import pytest

from scripts import build_site

SETTINGS = {"enabled": True, "client": "ca-pub-1234567890123456"}


@pytest.fixture
def source(tmp_path):
    shutil.copytree(build_site.ROOT / "docs", tmp_path / "docs")
    return tmp_path


def configure_adsense(source, **settings):
    (source / "docs" / "site.json").write_text(
        json.dumps({"adsense": {**SETTINGS, **settings}}), encoding="utf-8"
    )


@pytest.mark.parametrize("enabled", [True, False])
def test_adsense_tag_follows_settings(source, enabled):
    configure_adsense(source, enabled=enabled)
    page = (build_site.build_site(source) / "index.html").read_text(encoding="utf-8")
    tag = (
        '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
        '?client=ca-pub-1234567890123456" crossorigin="anonymous"></script>'
    )
    assert page.count(tag) == page.count("adsbygoogle.js") == int(enabled)


@pytest.mark.parametrize("invalid", [{"enabled": "false"}, {"client": "pub-1234567890123456"}])
def test_invalid_adsense_settings_fail_without_output(source, invalid):
    configure_adsense(source, **invalid)
    with pytest.raises(ValueError, match="docs/site.json"):
        build_site.build_site(source)
    assert not (source / "dist").exists()


def test_build_command_writes_a_sitemap_for_the_canonical_url(source, monkeypatch):
    monkeypatch.setattr(build_site, "ROOT", source)
    build_site.main()
    site = source / "dist" / "site"
    page = (site / "index.html").read_text(encoding="utf-8")
    canonical = re.search(r'<link rel="canonical" href="([^"]+)"', page)[1]
    locations = ElementTree.parse(site / "sitemap.xml").iter(
        "{http://www.sitemaps.org/schemas/sitemap/0.9}loc"
    )
    assert [location.text for location in locations] == [canonical]
    assert f'<meta property="og:url" content="{canonical}"' in page
