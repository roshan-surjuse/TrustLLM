# TRUSTLLM

### Hallucination Detection & Reliability Assessment

**Building Trust. Evaluating Intelligence. Improving AI Reliability.**

\<p align="center">
&#x20; \<a href="[https://trustllm.streamlit.app/](https://trustllm.streamlit.app/)">\<strong>🚀 LIVE APPLICATION\</strong>\</a> \&nbsp; | \&nbsp;
&#x20; \<a href="[https://github.com/roshan-surjuse/TrustLLM](https://github.com/roshan-surjuse/TrustLLM)">\<strong>GITHUB REPOSITORY\</strong>\</a>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-Application-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/NLP-Research-7C3AED?style=for-the-badge](https://img.shields.io/badge/NLP-Research-7C3AED?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/AI-Reliability-0891B2?style=for-the-badge](https://img.shields.io/badge/AI-Reliability-0891B2?style=for-the-badge)" />
\</p>

---

## 01 — Overview

Large Language Models (LLMs) have transformed how people generate and consume information. However, they can also produce statements that appear convincing but are unsupported or factually inconsistent.

This challenge is known as **AI Hallucination**.

**TrustLLM** is an NLP-based framework designed to investigate this problem by evaluating individual claims in AI-generated responses against reference evidence.

Rather than treating an entire response as a single unit, TrustLLM performs claim-level analysis using Natural Language Inference (NLI) and a TF-IDF similarity baseline.

The objective is to make AI-generated information easier to evaluate, interpret, and review.

## 02 — Core Capabilities

| Capability              | Description                                                 |
| ----------------------- | ----------------------------------------------------------- |
| Claim-level analysis    | Evaluates individual statements from AI-generated responses |
| Transformer NLI         | Classifies claims against reference evidence                |
| Contradiction detection | Identifies claims that conflict with supplied evidence      |
| Evidence assessment     | Identifies claims without sufficient supporting evidence    |
| TF-IDF baseline         | Provides lexical similarity measurements                    |
| User authentication     | Provides individual user login                              |
| Analysis history        | Maintains previous analysis records                         |
| Interactive dashboard   | Presents analysis results in a structured interface         |

## 03 — Research Methodology

TrustLLM uses two complementary approaches.

### A. Transformer-Based Natural Language Inference

The primary analysis uses:

`cross-encoder/nli-deberta-v3-small`

Each extracted claim is evaluated against the supplied reference evidence.

The model produces three classifications:

- **Supported (Entailment):** Evidence supports the claim.
- **Contradicted (Contradiction):** Evidence conflicts with the claim.
- **Not Enough Evidence (Neutral):** The evidence does not establish support or contradiction.

### B. TF-IDF Similarity Baseline

TF-IDF provides a lexical similarity comparison between the claim and reference evidence.

It helps examine textual overlap but does not independently establish whether a claim is factually correct.

Keeping these approaches separate allows the framework to distinguish semantic inference from lexical similarity.

## 04 — System Workflow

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
          +-------+-------+
          |               |
          v               v
      TRANSFORMER       TF-IDF
         NLI            BASELINE
          |               |
          v               v
     NLI VERDICTS     SIMILARITY
          |               |
          +-------+-------+
                  |
                  v
          ANALYSIS RESULTS
                  |
                  v
        HISTORY & EVALUATION
```

## 05 — Technology Stack

| Layer                       | Technologies              |
| --------------------------- | ------------------------- |
| Programming                 | Python                    |
| Application                 | Streamlit                 |
| Natural Language Processing | Hugging Face Transformers |
| NLI Model                   | DeBERTa                   |
| Machine Learning            | Scikit-learn              |
| Deep Learning               | PyTorch                   |
| Data Processing             | Pandas                    |
| Database                    | SQLite                    |

## 06 — Example Evaluation

**Generated response**

> The Earth revolves around the Sun. The Sun is a star. The Moon is larger than the Earth.

**Reference evidence**

> Earth revolves around the Sun and completes one orbit in approximately 365 days. The Sun is a star at the center of the Solar System. The Moon is Earth's natural satellite and is smaller than Earth.

**Transformer NLI evaluation**

| Claim                              | Classification  |
| ---------------------------------- | --------------- |
| Earth revolves around the Sun.     | 🟢 Supported    |
| The Sun is a star.                 | 🟢 Supported    |
| The Moon is larger than the Earth. | 🔴 Contradicted |

This example demonstrates how individual claims can receive different classifications within the same generated response.

## 07 — Installation & Execution

**Prerequisites:** Python 3.x and pip.

Clone the repository:

```bash
git clone https://github.com/roshan-surjuse/TrustLLM.git
```

Navigate to the project:

```bash
cd TrustLLM
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch TrustLLM:

```bash
streamlit run app.py
```

Open the local application:

`http://localhost:8501`

*Note: The Transformer model may need to be downloaded during its first use.*

## 08 — Research Objectives

1. Investigate hallucinations in AI-generated responses.
2. Evaluate individual claims against reference evidence.
3. Apply Natural Language Inference for semantic evidence assessment.
4. Compare transformer-based inference with lexical similarity.
5. Develop an interactive framework for AI reliability assessment.

## 09 — Limitations & Research Considerations

TrustLLM is an experimental research framework, not a guarantee of factual correctness.

- Classification quality depends on the quality of reference evidence.
- Transformer predictions can contain errors.
- TF-IDF similarity should not be interpreted as factual verification.
- Ambiguous and domain-specific claims may require additional context.
- Human review remains necessary for high-impact decisions.

## 10 — Future Research Directions

- Benchmark evaluation on established hallucination datasets.
- Comparison of multiple NLI architectures.
- Precision, recall, F1-score and confusion matrix analysis.
- Improved claim extraction and evidence retrieval.
- Domain-specific reliability assessment.
- Explainable AI techniques for claim-level decisions.

## 11 — Project Information

| Detail        | Information                   |
| ------------- | ----------------------------- |
| Project       | TrustLLM                      |
| Research Area | Artificial Intelligence & NLP |
| Focus         | Hallucination Detection       |
| Application   | AI Reliability Assessment     |
| Degree        | M.Sc. Computer Science        |
| Author        | Roshan Surjuse                |

---

\<p align="center">   \<strong>TRUSTLLM\</strong>\<br/>   Evaluating AI-generated information through evidence-based analysis.   \<br/>\<br/>   \<a href="[https://trustllm.streamlit.app/](https://trustllm.streamlit.app/)">Explore Live Application\</a> \</p>
