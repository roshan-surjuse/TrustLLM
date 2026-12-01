\<!-- ===================================================== -->

\<!--                    TRUSTLLM README                   -->

\<!-- ===================================================== -->

\<div align="center">

# TRUSTLLM

### HALLUCINATION DETECTION & RELIABILITY ASSESSMENT

**Building a More Reliable Way to Evaluate AI-Generated Information.**

\<br>

\<a href="[https://trustllm.streamlit.app/](https://trustllm.streamlit.app/)">
&#x20; \<img src="[https://img.shields.io/badge/EXPLORE_LIVE_APPLICATION-5865F2?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/EXPLORE_LIVE_APPLICATION-5865F2?style=for-the-badge\&logo=streamlit\&logoColor=white)" alt="Live Application">
\</a>
\<a href="[https://github.com/roshan-surjuse/TrustLLM](https://github.com/roshan-surjuse/TrustLLM)">
&#x20; \<img src="[https://img.shields.io/badge/VIEW_SOURCE_CODE-161B22?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/VIEW_SOURCE_CODE-161B22?style=for-the-badge\&logo=github\&logoColor=white)" alt="GitHub Repository">
\</a>

\<br>\<br>

\<img src="[https://img.shields.io/badge/PYTHON-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/PYTHON-3776AB?style=flat-square\&logo=python\&logoColor=white)">
\<img src="[https://img.shields.io/badge/STREAMLIT-FF4B4B?style=flat-square&logo=streamlit&logoColor=white](https://img.shields.io/badge/STREAMLIT-FF4B4B?style=flat-square\&logo=streamlit\&logoColor=white)">
\<img src="[https://img.shields.io/badge/NLP-7C3AED?style=flat-square](https://img.shields.io/badge/NLP-7C3AED?style=flat-square)">
\<img src="[https://img.shields.io/badge/TRANSFORMERS-FFD21E?style=flat-square&logo=huggingface&logoColor=black](https://img.shields.io/badge/TRANSFORMERS-FFD21E?style=flat-square\&logo=huggingface\&logoColor=black)">
\<img src="[https://img.shields.io/badge/AI_RELIABILITY-0891B2?style=flat-square](https://img.shields.io/badge/AI_RELIABILITY-0891B2?style=flat-square)">

\</div>

---

\<div align="center">

## INTELLIGENCE NEEDS EVIDENCE.

*An NLP-based framework for claim-level hallucination detection and reliability assessment in Large Language Models.*

\</div>

## 01 — THE PROJECT

Large Language Models are capable of generating human-like responses, but fluent language does not always guarantee factual accuracy.

They may produce:

- Unsupported information.
- Factually incorrect statements.
- Contradictions with available evidence.
- Convincing responses with insufficient factual grounding.

**TrustLLM** explores this challenge through an evidence-based claim evaluation framework.

It evaluates individual claims against user-provided reference evidence using Transformer-Based Natural Language Inference and a TF-IDF similarity baseline.

## 02 — EXPERIENCE TRUSTLLM

\<div align="center">

\<a href="[https://trustllm.streamlit.app/](https://trustllm.streamlit.app/)">
&#x20; \<img src="[https://img.shields.io/badge/LAUNCH_TRUSTLLM-OPEN_LIVE_APP-5865F2?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/LAUNCH_TRUSTLLM-OPEN_LIVE_APP-5865F2?style=for-the-badge\&logo=streamlit\&logoColor=white)">
\</a>

\<br>\<br>

**Application Preview**

\</div>

### Interface Gallery

Store real application screenshots in `screenshots/` and use these image references:

\<div align="center">

| DASHBOARD | CLAIM ANALYSIS |
| --------- | -------------- |
|           |                |

| NLI RESULTS | ANALYSIS HISTORY |
| ----------- | ---------------- |
|             |                  |

\</div>

*Screenshots will appear once the corresponding image files are added to the repository.*

## 03 — CORE CAPABILITIES

\<div align="center">

| CAPABILITY              | DESCRIPTION                                    |
| ----------------------- | ---------------------------------------------- |
| Claim-Level Analysis    | Evaluates individual statements                |
| Transformer-Based NLI   | Assesses semantic relationships with evidence  |
| Contradiction Detection | Identifies conflicting claims                  |
| Evidence Assessment     | Identifies insufficient supporting information |
| TF-IDF Baseline         | Measures lexical similarity                    |
| Interactive Dashboard   | Displays analysis results                      |
| User Authentication     | Provides individual login                      |
| Analysis History        | Stores previous analysis records               |
| CSV Export              | Supports result export                         |

\</div>

## 04 — THE INTELLIGENCE PIPELINE

\<div align="center">

```mermaid
flowchart TD
    A["AI-Generated Response"] --> B["Claim Extraction"]
    B --> C["Individual Claims"]
    C --> D["Reference Evidence"]
    D --> E["Evidence Evaluation"]
    E --> F["Transformer NLI"]
    E --> G["TF-IDF Baseline"]
    F --> H["Claim Classification"]
    G --> I["Lexical Similarity"]
    H --> J["Analysis Results"]
    I --> J
    J --> K["History & Export"]

    classDef main fill:#172554,stroke:#3B82F6,color:#FFFFFF
    classDef process fill:#312E81,stroke:#818CF8,color:#FFFFFF
    classDef result fill:#064E3B,stroke:#34D399,color:#FFFFFF

    class A,B,C,D main
    class E,F,G process
    class H,I,J,K result
```

\</div>

## 05 — NATURAL LANGUAGE INFERENCE

The primary semantic evaluation component uses:

**Model:** `cross-encoder/nli-deberta-v3-small`

The model evaluates a claim in relation to reference evidence.

\<div align="center">

| CLASSIFICATION      | INTERPRETATION                          |
| ------------------- | --------------------------------------- |
| SUPPORTED           | Evidence entails the claim              |
| CONTRADICTED        | Evidence conflicts with the claim       |
| NOT ENOUGH EVIDENCE | Evidence establishes neither conclusion |

\</div>

### TF-IDF Similarity Baseline

TF-IDF calculates lexical similarity between a claim and reference evidence.

It provides a comparison baseline, not independent proof of factual correctness.

**Important:** Semantic inference and lexical similarity represent different evaluation approaches.

## 06 — EXAMPLE EVALUATION

**AI-generated response**

```text
The Earth revolves around the Sun.
The Sun is a star.
The Moon is larger than the Earth.
```

**Reference evidence**

```text
Earth revolves around the Sun.

The Sun is a star at the center of the Solar System.

The Moon is Earth's natural satellite and is smaller than Earth.
```

**Illustrative evaluation**

| CLAIM                             | RESULT       |
| --------------------------------- | ------------ |
| Earth revolves around the Sun     | Supported    |
| The Sun is a star                 | Supported    |
| The Moon is larger than the Earth | Contradicted |

## 07 — TECHNOLOGY ARCHITECTURE

\<div align="center">

| LAYER            | TECHNOLOGY                |
| ---------------- | ------------------------- |
| Language         | Python                    |
| Application      | Streamlit                 |
| NLP              | Hugging Face Transformers |
| NLI Model        | DeBERTa                   |
| Machine Learning | Scikit-learn              |
| Deep Learning    | PyTorch                   |
| Data Processing  | Pandas                    |
| Database         | SQLite                    |

\</div>

## 08 — INSTALLATION

### Prerequisites

- Python 3.x
- pip
- Internet connection for initial model download

### Quick Start

**01. Clone**

```bash
git clone https://github.com/roshan-surjuse/TrustLLM.git
```

**02. Enter project directory**

```bash
cd TrustLLM
```

**03. Create virtual environment**

```bash
python -m venv venv
```

**04. Activate on Windows**

```powershell
venv\Scripts\activate
```

**05. Install dependencies**

```bash
pip install -r requirements.txt
```

**06. Run application**

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 09 — RESEARCH OBJECTIVES

1. Investigate hallucination challenges in Large Language Models.
2. Evaluate individual claims against reference evidence.
3. Apply Transformer-Based Natural Language Inference.
4. Compare semantic inference with lexical similarity.
5. Develop an interactive framework for AI reliability assessment.

## 10 — LIMITATIONS & RESEARCH CONSIDERATIONS

TrustLLM is an experimental research framework, not a guarantee of factual correctness.

- Predictions depend on reference evidence quality.
- Transformer models may produce incorrect classifications.
- Lexical similarity does not establish factual correctness.
- Ambiguous claims may require additional context.
- Human review remains important for high-impact applications.

## 11 — FUTURE RESEARCH

- Benchmark evaluation with established hallucination datasets.
- Comparison of multiple NLI architectures.
- Precision, Recall, F1-score and confusion matrix analysis.
- Improved claim extraction and evidence retrieval.
- Explainable AI for claim-level decisions.
- Domain-specific reliability assessment.

## 12 — PROJECT DETAILS

| FIELD         | INFORMATION                   |
| ------------- | ----------------------------- |
| Project       | TrustLLM                      |
| Degree        | M.Sc. Computer Science        |
| Research Area | Artificial Intelligence & NLP |
| Focus         | Hallucination Detection       |
| Application   | Reliability Assessment        |
| Author        | Roshan Surjuse                |

---

\<div align="center">

## TRUSTLLM

**EVIDENCE. INTELLIGENCE. RELIABILITY.**

\<br>

\<a href="[https://trustllm.streamlit.app/](https://trustllm.streamlit.app/)">   \<img src="[https://img.shields.io/badge/TRY_THE_LIVE_APPLICATION-5865F2?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/TRY_THE_LIVE_APPLICATION-5865F2?style=for-the-badge\&logo=streamlit\&logoColor=white)"> \</a>

\<br>\<br>

*Evaluating AI-generated information through evidence-based analysis.*

\</div>
