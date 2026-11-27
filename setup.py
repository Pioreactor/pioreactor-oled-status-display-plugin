# -*- coding: utf-8 -*-
from __future__ import annotations

from pathlib import Path

from setuptools import find_packages
from setuptools import setup


README = Path("README.md").read_text(encoding="utf-8")


setup(
    name="pioreactor-oled-status-display-plugin",
    version="0.2.3",
    license_files=("LICENSE.txt",),
    description="Show Pioreactor status on a 128x64 OLED display.",
    long_description=README,
    long_description_content_type="text/markdown",
    author_email="hello@pioreactor.com",
    author="Pioreactor",
    url="https://github.com/Pioreactor/pioreactor-oled-status-display-plugin",
    packages=find_packages(),
    include_package_data=True,
    # adafruit-circuitpython-ssd1306 and Pillow ship with Pioreactor images. Don't declare them:
    # Pioreactor's plugin install forced declared dependencies to their newest versions,
    # which replaced its pinned Adafruit-Blinka with an incompatible one.
    install_requires=[],
    entry_points={
        "pioreactor.plugins": "pioreactor_oled_status_display_plugin = oled_status_display",
    },
)
