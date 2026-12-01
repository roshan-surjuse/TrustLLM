# TrustLLM - M.Sc. Computer Science Research Project

### Design and Development of an NLP-Based Framework for Hallucination Detection and Reliability Assessment in Large Language Models

TrustLLM is an NLP-based academic research project designed to evaluate AI-generated answers against reference evidence and identify potentially unsupported or unreliable claims.

## Project Features

- **Secure User Authentication:** Registration and login using salted PBKDF2-HMAC-SHA256 password hashing.
- **Database Management:** SQLite database for user accounts and analysis history.
- **Claim Extraction:** Simple sentence and claim segmentation.
- **NLP-Based Analysis:** TF-IDF lexical similarity baseline.
- **Transformer-Based Analysis:** Optional pretrained DeBERTa Natural Language Inference model.
- **Claim-Level Evaluation:** Individual claim labels and evidence comparison.
- **Analysis History:** View previously performed analyses.
- **CSV Export:** Download analysis results for further evaluation.

## Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| Interface | Streamlit |
| NLP | Scikit-learn |
| Transformer | DeBERTa NLI |
| Deep Learning | PyTorch |
| Data Processing | Pandas |
| Database | SQLite |
| Styling | CSS |

## Live Application

**Live Demo:** https://trustllm.streamlit.app

**Source Code:** https://github.com/roshan-surjuse/TrustLLM

## Installation and Setup

### Requirements

- Python 3.10 or 3.11
- Git (optional)
- Internet connection for installing dependencies and downloading the optional Transformer model

### Run on Windows

**1. Clone the repository**

```powershell
git clone https://github.com/roshan-surjuse/TrustLLM.git
cd TrustLLM
```

**2. Create a virtual environment**

```powershell
python -m venv .venv
```

**3. Activate the environment**

```powershell
.venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
