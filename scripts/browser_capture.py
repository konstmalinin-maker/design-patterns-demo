"""Render a local HTML evidence page through Playwright Chromium."""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def main():
    source, output, height = sys.argv[1:]
    with sync_playwright() as runtime:
        browser = runtime.chromium.launch(
            executable_path=os.environ.get("CHROMIUM"),
            args=["--no-sandbox", "--no-zygote", "--single-process", "--disable-dev-shm-usage"],
        )
        page = browser.new_page(viewport={"width": 1280, "height": int(height)})
        page.goto(Path(source).resolve().as_uri())
        if Path(output).suffix == ".pdf":
            page.pdf(path=output, prefer_css_page_size=True, print_background=True)
        else:
            page.screenshot(path=output)
        browser.close()


if __name__ == "__main__":
    main()
