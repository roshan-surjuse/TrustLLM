# TrustLLM â€“ M.Sc. Computer Science Project

**Title:** Design and Development of an NLP-Based Framework for Hallucination Detection and Reliability Assessment in Large Language Models.

## Features
- User registration and login (salted PBKDF2-HMAC-SHA256 password hashes)
- SQLite user and analysis history database
- Simple claim/sentence segmentation
- TF-IDF lexical similarity baseline
- Optional pretrained Transformer NLI model (`cross-encoder/nli-deberta-v3-small`)
- Claim-level labels, CSV export, analysis history

## Run on Windows
1. Install Python 3.10 or 3.11 and tick **Add Python to PATH**.
2. Extract this ZIP.
3. Double-click `run_windows.bat`, or run these commands in PowerShell from this folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
4. Open the local URL printed by Streamlit (usually `http://localhost:8501`).
5. Create an account, sign in, paste an answer and evidence, then analyze.

The optional NLI model downloads model files on first use and may require several GB of disk space depending on the PyTorch installation. Uncheck the NLI option to use the lightweight TF-IDF baseline.

## Research integrity
TF-IDF similarity is not proof of factual correctness. Transformer NLI outputs are model predictions, not guarantees. Supply relevant trusted evidence and manually inspect each result. This ZIP does not contain fabricated accuracy, precision, recall, F1 or benchmark results. Conduct experiments on a labelled dataset and fill the report's result tables only with measured values.

## Database
`trustllm.db` is created automatically on first run. Keep it private because it stores usernames and analysis text. Passwords are not stored in plain text. This is an academic prototype, not a production authentication service.

## Suggested evaluation
Use a labelled factuality/NLI dataset; split train/validation/test without leakage; compare TF-IDF baseline and NLI model; report class-wise precision/recall/F1, confusion matrix, inference time, and limitations. Record model version, dataset version, hardware and random seed.

