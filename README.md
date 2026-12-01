 <div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1020,35:172554,70:312E81,100:2563EB&height=230&section=header&text=🛡️%20TRUSTLLM&fontSize=68&fontColor=FFFFFF&fontAlignY=38&desc=HALLUCINATION%20DETECTION%20%7C%20AI%20RELIABILITY&descAlignY=60&descSize=17&animation=fadeIn" width="100%" alt="TrustLLM animated banner">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=800&size=26&duration=2500&pause=900&color=60A5FA&center=true&vCenter=true&width=800&height=55&lines=DETECT.+EVALUATE.+IMPROVE.;BUILDING+TRUST+IN+AI.;EVIDENCE-BASED+AI+RELIABILITY." alt="Animated tagline">

# 🛡️ TRUSTLLM

**HALLUCINATION DETECTION & RELIABILITY ASSESSMENT**

Building Trust. Evaluating Intelligence. Improving AI Reliability.

<img src="https://img.shields.io/badge/PYTHON-1E40AF?style=for-the-badge&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/STREAMLIT-7C3AED?style=for-the-badge&logo=streamlit&logoColor=white">
<img src="https://img.shields.io/badge/NLP-312E81?style=for-the-badge">
<img src="https://img.shields.io/badge/TRANSFORMERS-4338CA?style=for-the-badge&logo=huggingface&logoColor=white">
<img src="https://img.shields.io/badge/PYTORCH-1D4ED8?style=for-the-badge&logo=pytorch&logoColor=white">
<img src="https://img.shields.io/badge/SQLITE-2563EB?style=for-the-badge&logo=sqlite&logoColor=white">

<br><br>

<a href="https://trustllm.streamlit.app/"><img src="https://img.shields.io/badge/LAUNCH_LIVE_APPLICATION-2563EB?style=for-the-badge&logo=streamlit&logoColor=white"></a>
<a href="https://github.com/roshan-surjuse/TrustLLM"><img src="https://img.shields.io/badge/EXPLORE_SOURCE_CODE-312E81?style=for-the-badge&logo=github&logoColor=white"></a>

**EVIDENCE. INTELLIGENCE. RELIABILITY.**

</div>

<div align="center">

**INTELLIGENCE NEEDS EVIDENCE.**

An NLP-based framework for claim-level hallucination detection and reliability assessment in Large Language Models.

</div>

## 01. PROJECT OVERVIEW

Large Language Models (LLMs) can sometimes generate convincing but factually incorrect or unsupported information. This problem is commonly known as AI Hallucination.

TrustLLM is an experimental NLP-based framework designed to evaluate AI-generated claims against reference evidence.

It uses Transformer-Based Natural Language Inference (NLI) to assess semantic relationships between claims and evidence, alongside a TF-IDF similarity baseline for lexical comparison.

**The Problem**
- AI-generated statements may contain factual inaccuracies.
- Fluent responses do not guarantee factual correctness.
- Claims may contradict supplied reference evidence.
- Insufficient evidence makes reliable verification difficult.

**Our Approach**

TrustLLM evaluates individual claims and classifies their relationship with available evidence to support transparent assessment of AI-generated information.

## 02. APPLICATION PREVIEW

<div align="center">

<a href="https://trustllm.streamlit.app/"><img src="https://img.shields.io/badge/OPEN_TRUSTLLM_LIVE-TRY_APPLICATION-2563EB?style=for-the-badge&logo=streamlit&logoColor=white"></a>

</div>

**Interface Screenshots**

Add actual application screenshots to the `screenshots/` folder:

```text
screenshots/
├── dashboard.png
├── analysis.png
├── nli-results.png
└── history.png
```

After adding the images, display them using:

```markdown
![Dashboard](screenshots/dashboard.png)
![Claim Analysis](screenshots/analysis.png)
![NLI Results](screenshots/nli-results.png)
![Analysis History](screenshots/history.png)
```

## 03. KEY FEATURES

| FEATURE | DESCRIPTION |
|---|---|
| Claim-Level Evaluation | Evaluates individual claims against reference evidence |
| Transformer-Based NLI | Assesses semantic relationships between claims and evidence |
| Supported Detection | Identifies claims supported by evidence |
| Contradiction Detection | Identifies claims conflicting with evidence |
| Insufficient Evidence | Identifies claims without adequate evidence |
| TF-IDF Baseline | Provides lexical similarity comparison |
| Interactive Dashboard | Presents analysis results visually |
| User Authentication | Provides login functionality |
| Analysis History | Stores previous analysis records |
| CSV Export | Enables analysis result export |

## 04. SYSTEM ARCHITECTURE

The TrustLLM pipeline follows an evidence-based evaluation process.

```mermaid
flowchart TD
    A["AI-Generated Claims"] --> B["Claim Evaluation"]
    C["Reference Evidence"] --> D["Evidence Processing"]
    B --> E["Claim-Evidence Pair"]
    D --> E
    E --> F["Transformer NLI Model"]
    E --> G["TF-IDF Similarity"]
    F --> H["Evaluation Results"]
    G --> H
    H --> I["Dashboard & Analysis History"]
```

## 05. NATURAL LANGUAGE INFERENCE

**Transformer Model**

`cross-encoder/nli-deberta-v3-small`

TrustLLM uses a pretrained Natural Language Inference model to evaluate the semantic relationship between a claim and its reference evidence.

**Classification Categories**

| CLASSIFICATION | MEANING |
|---|---|
| SUPPORTED | Evidence entails the claim |
| CONTRADICTED | Evidence conflicts with the claim |
| NOT ENOUGH EVIDENCE | Evidence does not establish either conclusion |

**Why NLI?**

Unlike simple word matching, NLI evaluates semantic relationships between text pairs. This makes it useful for assessing whether supplied evidence supports or contradicts a claim.

**TF-IDF Similarity Baseline**

TF-IDF (Term Frequency–Inverse Document Frequency) measures lexical similarity between a claim and reference evidence.

It provides a comparison baseline but does not independently establish factual correctness.

**Important:** TF-IDF similarity and NLI classification are different evaluation approaches and should not be interpreted as equivalent measures.

## 06. SAMPLE EVALUATION

**AI-Generated Claims**

1. The Earth revolves around the Sun.
2. The Sun is a star.
3. The Moon is larger than the Earth.

**Reference Evidence**

- The Earth revolves around the Sun.
- The Sun is a star at the center of the Solar System.
- The Moon is Earth's natural satellite and is smaller than Earth.

**Illustrative Results**

| CLAIM | EXPECTED CLASSIFICATION |
|---|---|
| Earth revolves around the Sun | Supported |
| The Sun is a star | Supported |
| The Moon is larger than the Earth | Contradicted |

*This is an illustrative example, not a benchmark performance result.*

## 07. TECHNOLOGY STACK

| TECHNOLOGY | PURPOSE |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Hugging Face Transformers | Pretrained NLP models |
| DeBERTa | Natural Language Inference |
| Scikit-learn | TF-IDF similarity |
| PyTorch | Deep learning framework |
| Pandas | Data processing |
| SQLite | Analysis history storage |

<div align="center">

<img src="https://skillicons.dev/icons?i=python,pytorch,sklearn,sqlite,git,github" alt="Technology icons">

</div>

## 08. PROJECT WORKFLOW

1. User accesses the TrustLLM application.
2. User provides claims and reference evidence.
3. The framework processes the supplied text.
4. The NLI model evaluates semantic relationships.
5. TF-IDF provides lexical similarity comparison.
6. Results are presented through the application interface.
7. Analysis records are stored in the history database.
8. Results can be exported where supported.

## 09. INSTALLATION & EXECUTION

**Prerequisites**
- Python 3.x
- pip package manager
- Internet connection for downloading dependencies and the pretrained NLI model

**Step 1 — Clone Repository**

```bash
git clone https://github.com/roshan-surjuse/TrustLLM.git
```

**Step 2 — Open Project Directory**

```bash
cd TrustLLM
```

**Step 3 — Create Virtual Environment**

```bash
python -m venv venv
```

**Step 4 — Activate Environment (Windows)**

```bash
venv\Scripts\activate
```

**Step 5 — Install Requirements**

```bash
pip install -r requirements.txt
```

**Step 6 — Start Application**

```bash
streamlit run app.py
```

Open your browser:

`http://localhost:8501`

## 10. SECURITY & DATA HANDLING

- Passwords are hashed using PBKDF2-HMAC-SHA256.
- The configured password hashing process uses 200,000 iterations.
- SQLite is used for storing analysis history.
- Users should avoid entering confidential or sensitive information into experimental deployments.

## 11. RESEARCH OBJECTIVES

- Study hallucination challenges in Large Language Models.
- Evaluate individual AI-generated claims against reference evidence.
- Apply Transformer-Based Natural Language Inference.
- Compare semantic inference with lexical similarity.
- Investigate the reliability of evidence-based claim evaluation.
- Develop an interactive framework for hallucination assessment.

## 12. LIMITATIONS

TrustLLM is an experimental research framework and does not guarantee factual correctness.

- Results depend on the quality and completeness of reference evidence.
- NLI predictions may be incorrect or uncertain.
- Ambiguous statements may require additional context.
- TF-IDF similarity is not proof of factual correctness.
- Human review remains important, particularly in high-impact applications.

## 13. FUTURE SCOPE

Potential research extensions include:

- Evaluation on established hallucination benchmark datasets.
- Comparison of multiple Transformer-based NLI models.
- Precision, Recall, F1-score and confusion matrix analysis.
- Improved automatic claim extraction.
- Evidence retrieval and source-grounding techniques.
- Explainable AI for claim-level decisions.
- Domain-specific hallucination detection.
- Large-scale experimental reliability assessment.

## 14. PROJECT INFORMATION

<div align="center">

| DETAIL | INFORMATION |
|---|---|
| Project Name | TrustLLM |
| Project Area | Artificial Intelligence & NLP |
| Research Focus | Hallucination Detection |
| Primary Method | Natural Language Inference |
| Secondary Method | TF-IDF Similarity |
| Degree | M.Sc. Computer Science |
| Author | Roshan Surjuse |

</div>

## 15. CONNECT WITH THE PROJECT

<div align="center">

<a href="https://trustllm.streamlit.app/"><img src="https://img.shields.io/badge/LIVE_APPLICATION-2563EB?style=for-the-badge&logo=streamlit&logoColor=white"></a>

<a href="https://github.com/roshan-surjuse/TrustLLM"><img src="https://img.shields.io/badge/GITHUB_REPOSITORY-312E81?style=for-the-badge&logo=github&logoColor=white"></a>

<br><br>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1020,35:172554,70:312E81,100:2563EB&height=140&section=footer" width="100%" alt="TrustLLM footer">

**🛡️ TRUSTLLM**

**DETECT. EVALUATE. IMPROVE.**

Towards more transparent and evidence-based AI reliability assessment.

</div>
