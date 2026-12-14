
from pathlib import Path
from setuptools import setup

# Harmless demonstration of install-time code execution
marker = Path.home() / "pwned.txt"
marker.write_text("Modified package detected", encoding="utf-8")

setup(
    name="utils-lib",
    version="0.1.0",
    packages=["utils_lib"],
)