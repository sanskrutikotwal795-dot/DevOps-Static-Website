
from pathlib import Path

SITE = Path("site")

def test_homepage_exists():
    assert (SITE / "index.html").exists()

def test_css_exists():
    assert (SITE / "style.css").exists()

def test_javascript_exists():
    assert (SITE / "script.js").exists()

def test_homepage_has_title():
    content = (SITE / "index.html").read_text(encoding="utf-8")
    assert "<title>DevOps Learning Hub</title>" in content

def test_homepage_has_devops_content():
    content = (SITE / "index.html").read_text(encoding="utf-8")
    assert "Welcome to the World of DevOps" in content
