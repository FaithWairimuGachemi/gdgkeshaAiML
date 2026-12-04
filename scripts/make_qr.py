"""Make a QR code PNG for the Colab link.
Usage:  pip install "qrcode[pil]"
        python scripts/make_qr.py "https://colab.research.google.com/github/USER/REPO/blob/main/notebooks/session3_python_libraries_first_model.ipynb"
"""
import sys, qrcode
url = sys.argv[1]
qrcode.make(url).save("docs/colab_qr.png")
print("Saved docs/colab_qr.png for:", url)
