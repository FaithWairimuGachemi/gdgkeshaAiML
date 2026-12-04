#!/usr/bin/env bash
# Builds the offline wheelhouse for the flash drives.
# Run on the SAME OS + Python version students will use (once per OS if mixed).
set -e
mkdir -p wheelhouse
python -m pip download -r requirements.txt -d wheelhouse
echo "Done. Copy wheelhouse/ to each flash drive."
echo "Students install offline with:"
echo "  python -m venv .venv && source .venv/bin/activate   (Windows: .venv\\Scripts\\activate)"
echo "  pip install --no-index --find-links=wheelhouse -r requirements.txt"
