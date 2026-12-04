# Facilitator Guide: Session 3 (55 min)

For Danson, Faith and Benaiah. Not for students.

## A. Publish everything (one time, about 30 minutes)

### 1. Create the GitHub repo
1. On GitHub, click **New repository**. Name it `gdg-maseno-ai-ml`. Set it to **Public** (Colab and the raw-data link only work for public repos).
2. From this folder:
   ```bash
   git init
   git add .
   git commit -m "Session 3 starter kit"
   git branch -M main
   git remote add origin https://github.com/YOUR-GITHUB-USERNAME/gdg-maseno-ai-ml.git
   git push -u origin main
   ```

### 2. Replace the username placeholder
`YOUR-GITHUB-USERNAME` appears in `README.md` and in the notebook. Replace it everywhere:
```bash
# Linux / macOS (on macOS use: sed -i '' ...)
grep -rl "YOUR-GITHUB-USERNAME" . | xargs sed -i 's/YOUR-GITHUB-USERNAME/your-real-username/g'
```
On Windows, use your editor's "Replace in files". Commit and push again.

### 3. Get the Colab link
Your link follows this pattern:
```
https://colab.research.google.com/github/<username>/gdg-maseno-ai-ml/blob/main/notebooks/session3_python_libraries_first_model.ipynb
```
Open it in a **private/incognito window** while signed in with a second Google account to confirm a student can open it.

### 4. Make the QR code
```bash
pip install "qrcode[pil]"
python scripts/make_qr.py "<your Colab link>"
```
This saves `docs/colab_qr.png`. Put it on the welcome slide and print a few copies for the setup desk. Test it on two phones.

### 5. Make the score-collection sheet
Create a Google Form (or Sheet) with: **Name, Model, Settings, Accuracy**. Paste the link into the notebook's "Share your score" section and the README. Set the form to allow responses without sign-in.

### 6. Build the flash-drive kit
```bash
bash scripts/make_wheelhouse.sh
```
Run it on the same OS and Python version students use (build once per OS if they differ). Copy to each flash drive: the whole repo folder, the `wheelhouse/` folder, the Ollama installer, the `gemma3:1b` model and the Antigravity installer (for later sessions).

## B. Test before the day
- [ ] Open the Colab link from a different Google account and **Runtime → Run all**: no errors
- [ ] QR code works on two phones
- [ ] Notebook loads data from GitHub (not only from the local file)
- [ ] Offline install from the wheelhouse works on a clean machine
- [ ] Feedback form and score sheet open without sign-in
- [ ] Full timed rehearsal: aim to finish in 50 minutes to leave a buffer

## C. Run of show (55 min)

| Time | Segment | Notebook section |
|---|---|---|
| 0-5 | Launch: open Colab, run setup cell, state the 5-minute rule | 0 |
| 5-12 | NumPy | 1 |
| 12-22 | Pandas | 2 |
| 22-30 | Matplotlib & Seaborn | 3 |
| 30-48 | First model, model swap, overfitting | 4 and 5 |
| 48-55 | Share scores, discuss, bridge line | 6 |

**Bridge line:** "That was prediction from data. After the break, we do generation from language."

If you run late, cut the Seaborn pairplot and the "Your turn" cells. Protect the modelling block.

## D. Roles
- **Lead (front):** keeps the pace and teaches.
- **Two helpers:** walk the room during the modelling block. If a bug takes more than 2 minutes, move on and fix it at the break.

## E. Known numbers (so nothing surprises you)
With `test_size=0.2, random_state=42`:

| Model | Test accuracy |
|---|---|
| Decision Tree (depth 3) | 0.838 |
| Logistic Regression | 0.887 |
| K-Nearest Neighbours | 0.850 |
| Random Forest | 0.887 |

- **Overfitting demo:** training accuracy reaches 1.00 at `max_depth=10`, while test accuracy stays around 0.84-0.88. Point at the **gap**. Test accuracy does not fall sharply on this dataset.
- **Cross-validation (stretch):** the depth-3 tree averages about **0.75** over 5 folds, lower than its 0.838 on this one split. Use this to show how a single split can flatter a model.
- Accuracy of **1.0** almost always means `passed` was left inside `X`.

## F. Common errors

| Symptom | Cause | Fix |
|---|---|---|
| `NameError: name 'df' is not defined` | Cells run out of order | Runtime → Restart session and run all |
| `ValueError: could not convert string to float` | Text column in X | Drop it or `pd.get_dummies(X)` |
| `ValueError: Input contains NaN` | Missing values (messy file) | `df.fillna(df.mean())` |
| Accuracy of 1.0 | Target left in X | Re-check `X = df.drop("passed", axis=1)` |
| Data won't load from GitHub | Repo is private, or username not replaced | Make repo public, fix URL, or upload the CSV |
| Plots don't appear | Missing `plt.show()` | Add it at the end of the cell |

## G. Backups to carry
- Notebook as `.ipynb` and as a PDF printout of the executed version
- Data on a flash drive
- Phone hotspot for Wi-Fi failure
- Spare chargers and an HDMI/USB-C adapter
