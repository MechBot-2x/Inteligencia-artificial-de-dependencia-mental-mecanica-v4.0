# scripts/validate_docs_links.py
import glob
from pathlib import Path

def check_links():
    for doc in glob.glob("docs/architecture/**/*.md"):
        # Validar referencias internas
