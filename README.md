# TRUSTLLM

### Hallucination Detection & Reliability Assessment

**An NLP-Based Framework for Evaluating the Reliability of AI-Generated Information**

<p align="center">
  <a href="https://trustllm.streamlit.app/"><strong>LIVE DEMO</strong></a>
  &nbsp; • &nbsp;
  <a href="https://github.com/roshan-surjuse/TrustLLM"><strong>GITHUB REPOSITORY</strong></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/NLP-Research-7C3AED?style=for-the-badge" alt="NLP">
  <img src="https://img.shields.io/badge/AI-Reliability-0891B2?style=for-the-badge" alt="AI Reliability">
</p>

---

## 01 | Introduction

Large Language Models can generate fluent, convincing responses while still producing inaccurate, unsupported, or contradictory information.

This problem is commonly known as **AI Hallucination**.

**TrustLLM** is an NLP-based research framework designed to assess claims in AI-generated responses using reference evidence.

Instead of evaluating an entire response as one unit, TrustLLM examines individual claims and applies Natural Language Inference (NLI) to identify whether the supplied evidence supports, contradicts, or fails to establish a claim.

The framework also includes a TF-IDF similarity baseline to provide a separate lexical comparison.

## 02 | Application Preview

Explore the live application:

<p align="center">
  <a href="https://trustllm.streamlit.app/">
    <img src="https://img.shields.io/badge/OPEN-TRUSTLLM%20APPLICATION-5B5FEF?style=for-the-badge&logo=streamlit&logoColor=white" alt="Open TrustLLM">
  </a>
</p>

### Screenshots

Add the actual application screenshots to the repository's `screenshots/` folder.

| Dashboard | Claim Analysis |
|---|---|
| `screenshots/dashboard.png` | `screenshots/analysis.png` |
| Add dashboard screenshot | Add analysis screenshot |

| NLI Results | Analysis History |
|---|---|
| `screenshots/nli-results.png` | `screenshots/history.png` |
| Add NLI results screenshot | Add history screenshot |

Once the image files are uploaded, replace this table with:

```markdown
<p align="center">
  <img src="screenshots/dashboard.png" width="48%" alt="TrustLLM Dashboard">
  <img src="screenshots/analysis.png" width="48%" alt="Claim Analysis">
</p>

<p align="center">
  <img src="screenshots/nli-results.png" width="48%" alt="NLI Results">
  <img src="screenshots/history.png" width="48%" alt="Analysis History">
</p>
```

## 03 | Key Features

| Feature | Description |
|---|---|
| Claim-Level Evaluation | Examines individual statements in generated responses |
| Transformer-Based NLI | Evaluates claims against reference evidence |
| Hallucination Assessment | Identifies supported, contradicted, and uncertain claims |
| Evidence-Based Analysis | Uses user-provided reference text |
| TF-IDF Baseline | Measures lexical similarity between claims and evidence |
| Interactive Dashboard | Displays analysis outcomes in a structured interface |
| User Authentication | Provides individual login functionality |
| Analysis History | Stores previous analysis records |
| CSV Export | Supports exporting analysis results |

## 04 | How TrustLLM Works

The framework follows an evidence-based evaluation workflow.

```text
        AI-GENERATED RESPONSE
                  |
                  v
           CLAIM EXTRACTION
                  |
                  v
          INDIVIDUAL CLAIMS
                  |
                  v
          REFERENCE EVIDENCE
                  |
           +------+------+
           |             |
           v             v
       NLI MODEL      TF-IDF
           |          BASELINE
           v             v
      NLI VERDICT    SIMILARITY
           |             |
           +------+------+
                  |
                  v
           FINAL ANALYSIS
                  |
                  v
          HISTORY & EXPORT
```

## 05 | Research Methodology

### A. Natural Language Inference (NLI)

TrustLLM uses the pretrained transformer model:

`cross-encoder/nli-deberta-v3-small`

The model evaluates the relationship between a claim and its reference evidence.

| Result | NLI Classification | Meaning |
|---|---|---|
| Supported | Entailment | Evidence supports the claim |
| Contradicted | Contradiction | Evidence conflicts with the claim |
| Not Enough Evidence | Neutral | Evidence is insufficient to establish either conclusion |

### B. TF-IDF Similarity Baseline

The TF-IDF approach calculates lexical similarity between a claim and reference evidence.

It provides a useful baseline for textual comparison, but similarity alone cannot establish factual correctness.

**Research distinction:** NLI evaluates semantic relationships, while TF-IDF measures lexical similarity. They should not be treated as interchangeable verification methods.

## 06 | Example Evaluation

**Generated response:**

```text
1. The Earth revolves around the Sun.
2. The Sun is a star.
3. The Moon is larger than the Earth.
```

**Reference evidence:**

```text
Earth revolves around the Sun.

The Sun is a star at the center of the Solar System.

The Moon is Earth's natural satellite and is smaller than Earth.
```

**Illustrative NLI evaluation:**

| Claim | Expected classification |
|---|---|
| Earth revolves around the Sun | Supported |
| The Sun is a star | Supported |
| The Moon is larger than the Earth | Contradicted |

The result depends on the supplied evidence and model prediction. This example illustrates the evaluation process, not a universal guarantee of correctness.

## 07 | Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Streamlit |
| NLP Framework | Hugging Face Transformers |
| NLI Architecture | DeBERTa |
| Machine Learning | Scikit-learn |
| Deep Learning | PyTorch |
| Data Processing | Pandas |
| Database | SQLite |

## 08 | Getting Started

### Requirements

- Python 3.x
- pip package manager
- Internet connection for initial model download

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/roshan-surjuse/TrustLLM.git
```

**2. Open the project directory**

```bash
cd TrustLLM
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the environment (Windows)**

```powershell
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Launch the application**

```bash
streamlit run app.py
```

Open the application at:

`http://localhost:8501`

**Note:** The NLI model may download automatically when it is used for the first time.

## 09 | Research Objectives

1. Study hallucination challenges in Large Language Models.
2. Evaluate individual AI-generated claims against reference evidence.
3. Apply transformer-based Natural Language Inference.
4. Compare semantic inference with lexical similarity.
5. Develop an interactive framework for reliability assessment.

## 10 | Limitations

TrustLLM is an experimental research framework. It does not guarantee that every claim is factually correct.

- Results depend on the quality and completeness of reference evidence.
- Transformer models can produce incorrect classifications.
- TF-IDF similarity is not factual verification.
- Ambiguous statements may require additional context.
- Human review remains important, especially for high-impact decisions.

## 11 | Future Scope

- Evaluation using established hallucination benchmarks.
- Comparison of multiple NLI models.
- Precision, Recall, F1-score and confusion matrix analysis.
- Improved claim extraction.
- Automated evidence retrieval.
- Explainable AI for claim-level predictions.
- Domain-specific reliability evaluation.

## 12 | Project Information

| Detail | Information |
|---|---|
| Project Name | TrustLLM |
| Research Area | Artificial Intelligence & NLP |
| Research Focus | Hallucination Detection |
| Application | Reliability Assessment |
| Degree | M.Sc. Computer Science |
| Author | Roshan Surjuse |

## 13 | Repository

**GitHub:** https://github.com/roshan-surjuse/TrustLLM

**Live Application:** https://trustllm.streamlit.app/

---

<p align="center">
  <strong>TRUSTLLM</strong>
  <br>
  Evidence-Based Evaluation of AI-Generated Information
  <br><br>
  <a href="https://trustllm.streamlit.app/">Explore the Live Application</a>
</p>
