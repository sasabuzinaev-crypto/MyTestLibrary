from pathlib import Path
from setuptools import setup, find_packages

ROOT = Path(__file__).resolve().parent
README_PATH = ROOT / "README.md"
long_description = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""

setup(
    name="mytestlibrary",
    version="0.1.0",
    packages=find_packages(),
    description="Round-robin survivor helper with a tiny timing decorator",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Codex Bot",
    license="MIT",
    license_files=("LICENSE",),
    install_requires=[],
    python_requires=">=3.9",
    url="https://github.com/sasabuzinaev-crypto/MyTestLibrary",
)
