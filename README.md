 <div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1020,35:172554,70:312E81,100:2563EB&height=200&section=header&text=🛡️%20TRUSTLLM&fontSize=65&fontColor=FFFFFF&fontAlignY=38&desc=HALLUCINATION%20DETECTION%20%7C%20AI%20RELIABILITY&descAlignY=60&animation=fadeIn" width="100%" alt="TrustLLM banner">

# TRUSTLLM

### HALLUCINATION DETECTION & RELIABILITY ASSESSMENT

**Building a More Reliable Way to Evaluate AI-Generated Information.**

<a href="https://trustllm.streamlit.app/"><img src="https://img.shields.io/badge/LIVE_APPLICATION-5865F2?style=for-the-badge&logo=streamlit&logoColor=white"></a>
<a href="https://github.com/roshan-surjuse/TrustLLM"><img src="https://img.shields.io/badge/GITHUB_REPOSITORY-161B22?style=for-the-badge&logo=github&logoColor=white"></a>

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white">
<img src="https://img.shields.io/badge/NLP-7C3AED?style=flat-square">
<img src="https://img.shields.io/badge/Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black">
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white">

</div>

---

## 01 — THE PROJECT

Large Language Models can generate convincing responses that may contain incorrect or unsupported information.

**TrustLLM** evaluates individual AI-generated claims against reference evidence using Natural Language Inference (NLI) and TF-IDF similarity.

## 02 — CORE FEATURES

- Claim-level evaluation against reference evidence.
- Transformer-based Natural Language Inference.
- Supported, Contradicted and Not Enough Evidence classifications.
- TF-IDF lexical similarity baseline.
- Interactive dashboard and analysis history.
- User authentication and CSV export.

## 03 — HOW IT WORKS

```mermaid
flowchart TD
    A["AI-Generated Response"] --> B["Claim Evaluation"]
    B --> C["Reference Evidence"]
    C --> D["Evidence Processing"]
    D --> E["Transformer NLI"]
    D --> F["TF-IDF Similarity"]
    E --> G["Evaluation Results"]
    F --> G
    G --> H["Dashboard & History"]
```

## 04 — NLI MODEL

**Model:** `cross-encoder/nli-deberta-v3-small`

| RESULT | MEANING |
|---|---|
| Supported | Evidence supports the claim |
| Contradicted | Evidence conflicts with the claim |
| Not Enough Evidence | Evidence is insufficient |

**TF-IDF** provides lexical similarity, not proof of factual correctness.

## 05 — SAMPLE RESULT

| CLAIM | RESULT |
|---|---|
| Earth revolves around the Sun | Supported |
| The Sun is a star | Supported |
| The Moon is larger than Earth | Contradicted |

*Illustrative example, not benchmark performance.*

## 06 — TECHNOLOGY STACK

Python · Streamlit · Hugging Face Transformers · DeBERTa · PyTorch · Scikit-learn · Pandas · SQLite

## 07 — INSTALLATION

```bash
git clone https://github.com/roshan-surjuse/TrustLLM.git
cd TrustLLM
python -m venv venv
```

**Windows activation:**

```powershell
venv\Scripts\activate
```

**Install and run:**

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open: `http://localhost:8501`

## 08 — RESEARCH SCOPE

- Evidence-based hallucination assessment.
- Semantic and lexical evaluation comparison.
- Future scope: benchmark datasets, model comparison, F1-score evaluation and explainable AI.

## 09 — PROJECT DETAILS

| FIELD | INFORMATION |
|---|---|
| Project | TrustLLM |
| Degree | M.Sc. Computer Science |
| Research Area | Artificial Intelligence & NLP |
| Author | Roshan Surjuse |

---

<div align="center">

<a href="https://trustllm.streamlit.app/"><img src="https://img.shields.io/badge/TRY_TRUSTLLM-5865F2?style=for-the-badge&logo=streamlit&logoColor=white"></a>

**🛡️ TRUSTLLM**

*EVIDENCE. INTELLIGENCE. RELIABILITY.*

</div>
