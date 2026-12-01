
import os
import re
import sqlite3
import hashlib
import hmac
import secrets
from datetime import datetime

import streamlit as st
from login import login_screen

# APP CONFIG
APP_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(APP_DIR, "trustllm.db")
CSS_PATH = os.path.join(APP_DIR, "style.css")

MODEL_NAME = os.getenv(
    "TRUSTLLM_NLI_MODEL",
    "cross-encoder/nli-deberta-v3-small"
)

st.set_page_config(
    page_title="TrustLLM",
    page_icon="ðŸ›¡ï¸",
    layout="wide",
    initial_sidebar_state="expanded"
)


# LOAD LOCAL CSS
ANIMATION_PATH = os.path.join(APP_DIR, "animation.css")

def load_css():
    for path in (CSS_PATH, ANIMATION_PATH):
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                st.markdown(
                    f"<style>{f.read()}</style>",
                    unsafe_allow_html=True
                )

load_css()


# DATABASE
def connect():
    return sqlite3.connect(DB_PATH, timeout=10)


def init_db():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt BLOB NOT NULL,
                password_hash BLOB NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                claim TEXT NOT NULL,
                evidence TEXT NOT NULL,
                verdict TEXT NOT NULL,
                score REAL NOT NULL,
                method TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)

        con.execute("""
            CREATE INDEX IF NOT EXISTS idx_analysis_user
            ON analyses(user_id, id)
        """)


# AUTHENTICATION
def hash_password(password, salt=None):
    salt = salt or secrets.token_bytes(16)

    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200_000
    )

    return salt, digest


def register(username, password):
    salt, digest = hash_password(password)

    try:
        with connect() as con:
            con.execute(
                """INSERT INTO users
                (username,salt,password_hash,created_at)
                VALUES(?,?,?,?)""",
                (
                    username.strip(),
                    salt,
                    digest,
                    datetime.now().isoformat(timespec="seconds")
                )
            )

        return True, "Account created. Please sign in."

    except sqlite3.IntegrityError:
        return False, "That username already exists."


def authenticate(username, password):
    with connect() as con:
        row = con.execute(
            "SELECT id,salt,password_hash FROM users WHERE username=?",
            (username.strip(),)
        ).fetchone()

    if not row:
        return None

    _, digest = hash_password(password, row[1])

    return (
        row[0]
        if hmac.compare_digest(digest, row[2])
        else None
    )


# CLAIM EXTRACTION
def split_claims(text):
    chunks = re.split(r"(?<=[.!?])\s+|\n+", text.strip())

    return [
        x.strip(" â€¢\t")
        for x in chunks
        if len(x.strip()) > 12
    ]


# FAST TF-IDF BATCH PROCESSING
def baseline_check_many(claims, evidence):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        stop_words="english"
    )

    matrix = vectorizer.fit_transform(claims + [evidence])

    scores = cosine_similarity(
        matrix[:-1],
        matrix[-1:]
    ).flatten()

    results = []

    for score in scores:
        score = float(score)

        verdict = (
            "Potentially Supported â€” review evidence"
            if score >= 0.25
            else "Insufficient lexical match â€” review"
        )

        results.append((
            verdict,
            score,
            "TF-IDF baseline (not an entailment model)"
        ))

    return results


# TRANSFORMER NLI
@st.cache_resource(show_spinner="Loading NLI model...")
def load_nli():
    from transformers import pipeline

    return pipeline(
        "text-classification",
        model=MODEL_NAME,
        tokenizer=MODEL_NAME,
        truncation=True,
        max_length=512
    )


def nli_check_many(claims, evidence):
    model = load_nli()

    inputs = [
        {"text": evidence, "text_pair": claim}
        for claim in claims
    ]

    predictions = model(inputs, batch_size=8)

    results = []

    fallback = {
        0: "contradiction",
        1: "entailment",
        2: "neutral"
    }

    id2label = model.model.config.id2label

    for prediction in predictions:
        label = str(prediction["label"]).lower()
        score = float(prediction["score"])

        if label.startswith("label_"):
            idx = int(label.split("_")[-1])
            mapped = str(
                id2label.get(idx, fallback.get(idx, label))
            ).lower()

            label = (
                fallback.get(idx, mapped)
                if mapped.startswith("label_")
                else mapped
            )

        if "entail" in label:
            verdict = "Supported"
        elif "contrad" in label:
            verdict = "Contradicted"
        else:
            verdict = "Not Enough Evidence"

        results.append((
            verdict,
            score,
            "Transformer NLI"
        ))

    return results


# SAVE RESULTS
def save_analysis(user_id, claim, evidence, verdict, score, method):
    with connect() as con:
        con.execute(
            """INSERT INTO analyses
            (user_id,claim,evidence,verdict,score,method,created_at)
            VALUES(?,?,?,?,?,?,?)""",
            (
                user_id,
                claim,
                evidence,
                verdict,
                score,
                method,
                datetime.now().isoformat(timespec="seconds")
            )
        )


# ANALYSIS PAGE
def analyze_page(user_id):
    st.title("âœ¦ Hallucination Analysis")

    st.caption(
        "Evaluate AI-generated claims against trusted reference evidence."
    )

    left, right = st.columns(2, gap="large")

    with left:
        st.markdown("### ðŸ§  AI Generated Answer")

        answer = st.text_area(
            "LLM-generated answer",
            height=240,
            placeholder="Paste the AI-generated answer here...",
            label_visibility="collapsed"
        )

    with right:
        st.markdown("### ðŸ“š Reference Evidence")

        evidence = st.text_area(
            "Evidence / reference text",
            height=240,
            placeholder="Paste trusted reference information here...",
            label_visibility="collapsed"
        )

    use_nli = st.checkbox(
        "Use Transformer NLI model (first use requires model download)",
        value=False
    )

    if st.button(
        "âœ¦ ANALYZE CLAIMS",
        type="primary",
        use_container_width=True
    ):

        if not answer.strip() or not evidence.strip():
            st.warning("Please provide both answer and evidence.")
            return

        claims = split_claims(answer)

        if not claims:
            claims = [answer.strip()]

        try:
            with st.spinner("Analyzing factual claims..."):

                if use_nli:
                    results = nli_check_many(claims, evidence)
                else:
                    results = baseline_check_many(claims, evidence)

                rows = []

                for claim, result in zip(claims, results):
                    verdict, score, method = result

                    rows.append({
                        "Claim": claim,
                        "Assessment": verdict,
                        "Model score": round(score, 4),
                        "Method": method
                    })

                    save_analysis(
                        user_id,
                        claim,
                        evidence,
                        verdict,
                        score,
                        method
                    )

            import pandas as pd

            df = pd.DataFrame(rows)

            st.markdown("## Analysis Results")

            total = len(rows)
            supported = sum(
                r["Assessment"] == "Supported" for r in rows
            )
            contradicted = sum(
                r["Assessment"] == "Contradicted" for r in rows
            )
            unsupported = total - supported - contradicted

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("Total Claims", total)
            c2.metric("Supported", supported)
            c3.metric("Contradicted", contradicted)
            c4.metric("Insufficient Evidence", unsupported)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )



            st.download_button(
                "Download Results CSV",
                df.to_csv(index=False).encode("utf-8"),
                "trustllm_results.csv",
                "text/csv"
            )

            st.info(
                "TF-IDF similarity is not proof of factual correctness. "
                "NLI predictions also require evidence review."
            )

        except Exception as exc:
            st.error(f"Analysis error: {exc}")


# HISTORY PAGE
def history_page(user_id):
    st.title("Analysis History")

    with connect() as con:
        rows = con.execute(
            """SELECT claim,verdict,score,method,created_at
            FROM analyses
            WHERE user_id=?
            ORDER BY id DESC""",
            (user_id,)
        ).fetchall()

    if not rows:
        st.info("No saved analyses yet.")
        return

    import pandas as pd

    df = pd.DataFrame(
        rows,
        columns=[
            "Claim",
            "Assessment",
            "Model Score",
            "Method",
            "Date"
        ]
    )

    search = st.text_input("Search previous analyses")

    if search.strip():
        df = df[
            df["Claim"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Export History CSV",
        df.to_csv(index=False).encode("utf-8"),
        "trustllm_history.csv",
        "text/csv"
    )



# ABOUT PAGE
def about_page():
    with st.container(key="about_page"):
        st.markdown("""
        <div class="about-header">
            <h1>ðŸ§  TRUSTLLM</h1>
            <p>Developed by Roshan S. Surjuse</p>
            <h2>ABOUT PROJECT</h2>
            <span>RESEARCH PROJECT Â· M.SC. COMPUTER SCIENCE</span>
        </div>

        <h2 class="about-title">
            Design and Development of an NLP-Based Framework for
            Hallucination Detection and Reliability Assessment in
            Large Language Models
        </h2>

        <div class="guide-card">
                    <span>UNDER THE GUIDANCE OF</span>
                    <h2>Prof. Dr. A. M. Sote</h2>
                    <p>Head of Department Â· Computer Science</p>
                    <hr>
                    <span>UNDER THE CO-GUIDANCE OF</span>
                    <h2>Lect. M. Wankhade</h2>
                    <p>Department of Computer Science</p>
                </div>

        <p class="about-description">
            TrustLLM is an NLP-based framework designed to identify
            potential hallucinations in Large Language Model responses
            by evaluating generated claims against supporting evidence.
        </p>

        <div class="about-card">
            <h3>âš™ï¸ Core Technologies</h3>
            <div class="tech-list">
                <span>Python</span><span>Streamlit</span>
                <span>NLP</span><span>TF-IDF</span>
                <span>DeBERTa NLI</span><span>SQLite</span>
            </div>
        </div>

        <div class="about-card">
            <h3>ðŸŽ¯ Key Objectives</h3>
            <p>âœ“ Claim-level hallucination detection</p>
            <p>âœ“ Evidence-based verification</p>
            <p>âœ“ Supported, Contradicted and Not Enough Evidence classification</p>
            <p>âœ“ LLM response reliability assessment</p>
        </div>

        <div class="about-card">
            <h3>ðŸ”¬ Research Methods</h3>
            <p>â€¢ TF-IDF lexical similarity baseline</p>
            <p>â€¢ Transformer Natural Language Inference</p>
            <p>â€¢ Claim-level evidence assessment</p>
            <p>â€¢ Reliability analysis</p>
        </div>

        <div class="about-card">
            <h3>ðŸ“Š Research Evaluation</h3>
            <div class="tech-list">
                <span>Precision</span><span>Recall</span>
                <span>F1-score</span><span>Confusion Matrix</span>
                <span>AUROC</span>
            </div>
        </div>

        <div class="about-card">
            <h3>âš ï¸ Limitations</h3>
            <p>TF-IDF similarity cannot establish factual truth.
            NLI predictions are not guarantees of correctness.
            Experimental evaluation requires labelled datasets.</p>
        </div>



        <div class="about-footer">
            ANALYZE Â· VERIFY Â· ASSESS RELIABILITY
        </div>
        """, unsafe_allow_html=True)


# MAIN DASHBOARD

def main_app():
    user_id = st.session_state.user_id

    with st.sidebar:
        st.markdown("## ðŸ›¡ï¸ TrustLLM")
        st.caption("AI RESEARCH PLATFORM")
        st.divider()

        st.write(f"Signed in as **{st.session_state.username}**")

        page = st.radio(
            "Navigation",
            [
                "Dashboard",
                "Analyze Answer",
                "History",
                "About Project"
            ]
        )

        st.divider()

        if st.button("Logout", use_container_width=True):
            for key in ("user_id", "username"):
                st.session_state.pop(key, None)

            st.rerun()

    if page == "Dashboard":
        st.title("Welcome to TrustLLM")

        st.caption(
            "Intelligent Hallucination Detection & Reliability Assessment"
        )

        with connect() as con:
            total = con.execute(
                "SELECT COUNT(*) FROM analyses WHERE user_id=?",
                (user_id,)
            ).fetchone()[0]

            supported = con.execute(
                """SELECT COUNT(*) FROM analyses
                WHERE user_id=? AND verdict='Supported'""",
                (user_id,)
            ).fetchone()[0]

            contradicted = con.execute(
                """SELECT COUNT(*) FROM analyses
                WHERE user_id=? AND verdict='Contradicted'""",
                (user_id,)
            ).fetchone()[0]

            insufficient = con.execute(
                """SELECT COUNT(*) FROM analyses
                WHERE user_id=? AND verdict='Not Enough Evidence'""",
                (user_id,)
            ).fetchone()[0]

            nli_total = con.execute(
                """SELECT COUNT(*) FROM analyses
                WHERE user_id=? AND method='Transformer NLI'""",
                (user_id,)
            ).fetchone()[0]

            tfidf_total = con.execute(
                """SELECT COUNT(*) FROM analyses
                WHERE user_id=? AND method LIKE 'TF-IDF%'""",
                (user_id,)
            ).fetchone()[0]

        a, b, c, d = st.columns(4)

        a.metric("Claims Analyzed", total)
        b.metric("Supported Claims", supported)
        c.metric("Contradicted Claims", contradicted)
        d.metric("Not Enough Evidence", insufficient)

        st.divider()

        e, f = st.columns(2)

        e.metric("Transformer NLI Analyses", nli_total)
        f.metric("TF-IDF Analyses", tfidf_total)


        st.divider()

        with st.container(border=True):
            st.markdown("## ðŸ§  AI Analysis Center")
            st.caption("RESEARCH WORKSPACE")

            st.write(
                "Analyze LLM answers, verify evidence and "
                "detect hallucinations."
            )

            st.markdown("ðŸ”¹ TF-IDF  |  ðŸ”¹ NLI Analysis")

            if st.button("ðŸš€ START NEW ANALYSIS", type="primary"):
                st.session_state.open_analysis = True
                st.rerun()

        if st.session_state.pop("open_analysis", False):
            analyze_page(user_id)

    elif page == "Analyze Answer":
        analyze_page(user_id)

    elif page == "History":
        history_page(user_id)

    else:
        about_page()



# APPLICATION ENTRY POINT
init_db()

if "user_id" not in st.session_state:
    login_screen(authenticate, register)
else:
    main_app()
