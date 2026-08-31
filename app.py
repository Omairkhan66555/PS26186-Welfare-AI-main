
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="PS 26186 | Welfare Risk Assessment",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = Path(__file__).parent
DATA = BASE / "synthetic_personnel_wellness.csv"

FEATURES = [
    "deployment_days", "duty_load", "consecutive_duty_days",
    "leave_gap_days", "training_load", "transfer_recent",
    "stress_score", "fatigue_score", "sleep_quality"
]

LABELS = {
    "deployment_days": "Extended deployment",
    "duty_load": "Duty workload",
    "consecutive_duty_days": "Consecutive duty",
    "leave_gap_days": "Leave gap",
    "training_load": "Training load",
    "transfer_recent": "Recent transfer",
    "stress_score": "Self-reported stress",
    "fatigue_score": "Fatigue",
    "sleep_quality": "Sleep quality",
}

@st.cache_data
def load_data():
    return pd.read_csv(DATA)

@st.cache_resource
def train_model():
    d = load_data()
    m = RandomForestRegressor(n_estimators=250, random_state=26186, min_samples_leaf=3)
    m.fit(d[FEATURES], d["risk_score"])
    return m

def affective_text_analysis(text):
    positive = {"good","fine","calm","rested","positive","comfortable","better","relaxed","okay","ok"}
    stress = {"stress","stressed","pressure","pressured","worried","anxious","anxiety","tense","overwhelmed","difficult"}
    fatigue = {"tired","exhausted","fatigue","fatigued","sleep","sleeping","insomnia","drained","restless"}
    words = set(text.lower().replace(","," ").replace("."," ").replace("!"," ").replace("?"," ").split())
    sh = len(words & stress)
    fh = len(words & fatigue)
    ph = len(words & positive)
    signal = sh + fh - ph
    affect = "Elevated" if signal >= 3 else ("Watch" if signal >= 1 else "No elevated textual signal")
    return affect, sh, fh

def risk_band(score):
    if score < 40:
        return "Low", "🟢"
    if score < 70:
        return "Moderate", "🟠"
    return "Elevated", "🔴"

def recommendations(score):
    if score >= 70:
        return [
            "Welfare officer review",
            "Consider duty / workload review",
            "Offer voluntary counselling or support",
            "Schedule follow-up wellness assessment"
        ]
    if score >= 40:
        return [
            "Routine welfare follow-up",
            "Review workload and rest opportunities",
            "Offer voluntary wellness resources"
        ]
    return [
        "Continue routine welfare support",
        "Encourage regular wellness check-ins"
    ]

model = train_model()
data = load_data()

# ---------- Styling ----------
# ---------- Premium Defence-Tech Styling ----------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #07111f;
    --panel: #0c1929;
    --panel2: #101f33;
    --border: #1d344d;
    --text: #e8f1f8;
    --muted: #8da3b8;
    --cyan: #32d6e8;
    --green: #35d39a;
    --amber: #ffb84d;
    --red: #ff5c6c;
}

/* Main application */
.stApp {
    background:
        radial-gradient(circle at 80% 0%, rgba(50,214,232,0.08), transparent 30%),
        radial-gradient(circle at 0% 40%, rgba(53,211,154,0.04), transparent 25%),
        #07111f;
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

/* subtle grid */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    opacity: 0.025;
    background-image:
        linear-gradient(#ffffff 1px, transparent 1px),
        linear-gradient(90deg, #ffffff 1px, transparent 1px);
    background-size: 40px 40px;
}

/* Headings */
h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f3f8fc !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #081522;
    border-right: 1px solid #193149;
}

section[data-testid="stSidebar"] * {
    color: #dce9f2;
}

/* Cards */
.welfare-card {
    background: linear-gradient(145deg, #0e1d2e, #091624);
    border: 1px solid #1b344b;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 10px 35px rgba(0,0,0,0.18);
}

.hero {
    background:
        linear-gradient(120deg, rgba(50,214,232,0.09), transparent 45%),
        linear-gradient(145deg, #0d2033, #091522);
    border: 1px solid #1c4055;
    border-radius: 22px;
    padding: 30px 34px;
    margin-bottom: 22px;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "26186";
    position: absolute;
    right: 25px;
    top: 15px;
    font-size: 80px;
    font-weight: 800;
    color: rgba(255,255,255,0.025);
}

.eyebrow {
    color: #32d6e8;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.7rem;
    font-weight: 700;
    color: #f4f9fc;
    margin: 5px 0;
}

.hero-sub {
    color: #91a8bd;
    font-size: 0.98rem;
    max-width: 800px;
}

/* Status pills */
.status {
    display: inline-block;
    padding: 6px 11px;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    margin-right: 7px;
}

.status-online {
    background: rgba(53,211,154,0.10);
    color: #35d39a;
    border: 1px solid rgba(53,211,154,0.25);
}

.status-ai {
    background: rgba(50,214,232,0.10);
    color: #32d6e8;
    border: 1px solid rgba(50,214,232,0.25);
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #0c1929;
    border: 1px solid #1a3249;
    padding: 15px 18px;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #8da3b8 !important;
}

div[data-testid="stMetricValue"] {
    color: #edf7fb !important;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    border: 1px solid #24506a;
    font-weight: 700;
    min-height: 44px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #32d6e8;
    box-shadow: 0 0 20px rgba(50,214,232,0.14);
}

/* Primary */
.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #0b7180, #1599a8);
    color: white;
    border: none;
}

/* Inputs */
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] > div {
    background: #0c1929 !important;
    border-color: #1b344b !important;
    color: #e8f1f8 !important;
}

/* Sliders */
div[data-testid="stSlider"] {
    padding-bottom: 8px;
}

/* Tabs */
button[data-baseweb="tab"] {
    color: #8299ae !important;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #32d6e8 !important;
}

/* Result cards */
.risk-result {
    background: linear-gradient(145deg, #101f31, #091522);
    border: 1px solid #25445d;
    border-radius: 18px;
    padding: 23px;
    min-height: 145px;
}

.risk-number {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    line-height: 1;
    color: #f5fbff;
}

.risk-label {
    color: #8da3b8;
    font-size: 0.82rem;
    margin-top: 8px;
}

/* Section label */
.section-kicker {
    color: #32d6e8;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    font-size: 0.72rem;
    font-weight: 800;
    margin-bottom: 4px;
}

/* Warning / privacy */
.demo-note {
    background: rgba(50,214,232,0.045);
    border: 1px solid rgba(50,214,232,0.15);
    border-radius: 14px;
    padding: 16px 18px;
    color: #a9bdcd;
}

.privacy-note {
    background: rgba(53,211,154,0.05);
    border: 1px solid rgba(53,211,154,0.18);
    border-radius: 14px;
    padding: 15px;
}

/* Footer */
.footer {
    text-align: center;
    color: #60778c;
    font-size: 0.75rem;
    padding: 20px 0;
}

/* =========================================================
   PREMIUM COMMAND CENTRE HERO
   ========================================================= */

.hero-title-block {
    position: relative;
    padding: 24px 0 28px 0;
    margin-bottom: 8px;
    overflow: hidden;
}

/* small command identifier */
.hero-eyebrow {
    color: #32d6e8;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.24em;
    text-transform: uppercase;
    margin-bottom: 16px;
}

/* BIG MAIN TITLE */
.hero-main-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 3.55rem;
    line-height: 0.98;
    font-weight: 800;
    letter-spacing: -0.045em;
    color: #f3f8fc;
    text-shadow: 0 0 35px rgba(50,214,232,0.08);
}

/* cyan accent line */
.hero-main-title span {
    color: #32d6e8;
}

/* subtitle */
.hero-description {
    margin-top: 20px;
    color: #8da3b8;
    font-size: 1rem;
    letter-spacing: 0.015em;
    max-width: 760px;
}

/* system information pills */
.hero-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 22px;
}

.hero-meta span {
    display: inline-block;
    padding: 6px 11px;
    border-radius: 999px;
    border: 1px solid #1d344d;
    background: rgba(12,25,41,0.72);
    color: #8da3b8;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.06em;
}

/* glowing command line */
.hero-title-block::after {
    content: "";
    display: block;
    width: 150px;
    height: 3px;
    margin-top: 26px;
    border-radius: 10px;
    background: linear-gradient(
        90deg,
        #32d6e8,
        rgba(50,214,232,0)
    );
    box-shadow: 0 0 14px rgba(50,214,232,0.25);
}

/* responsive */
@media (max-width: 900px) {
    .hero-main-title {
        font-size: 2.5rem;
    }
}

@media (max-width: 600px) {
    .hero-main-title {
        font-size: 2rem;
    }

    .hero-eyebrow {
        font-size: 0.62rem;
    }
}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
# ---------- Mission Control Sidebar ----------
with st.sidebar:

    st.markdown("""
    <div style="padding:8px 0 18px 0;">
        <div class="eyebrow">SIH • PS 26186</div>
        <h2 style="margin:4px 0;">Welfare Intelligence</h2>
        <div style="color:#718aa0;font-size:0.78rem;">
            Early-warning decision support
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🎯 Personnel Selection")

    available_ids = data["personnel_id"].tolist()
    default_index = available_ids.index("P-0002") if "P-0002" in available_ids else 0

    selected_id = st.selectbox(
        "Personnel ID",
        available_ids,
        index=default_index
    )

    selected_record = data[data["personnel_id"] == selected_id].iloc[0]

    st.markdown(f"""
    <div class="welfare-card" style="padding:15px;margin:10px 0 14px 0;">
        <div style="color:#718aa0;font-size:0.7rem;">SELECTED PERSONNEL</div>
        <div style="font-size:1.3rem;font-weight:800;color:#edf7fb;">
            {selected_id}
        </div>
        <div style="color:#32d6e8;font-size:0.82rem;">
            UNIT • {selected_record['unit_id']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("LOAD PERSONNEL", use_container_width=True):
        st.session_state["selected_personnel"] = selected_id
        st.session_state["loaded_record"] = selected_record.to_dict()
        st.rerun()

    st.markdown("---")

    st.markdown("### SYSTEM STATUS")

    st.markdown("""
    <div style="line-height:2;">
        <span class="status status-online">● ONLINE</span>
        <span class="status status-ai">AI ENGINE</span>
    </div>
    <div style="color:#718aa0;font-size:0.75rem;margin-top:8px;">
        Random Forest • 250 estimators<br>
        Affective signal layer • Active<br>
        Dataset • Synthetic / secured
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div class="privacy-note">
        <b>🔒 PRIVACY BY DESIGN</b><br>
        <span style="font-size:0.75rem;color:#8da3b8;">
        Demonstration uses synthetic personnel records.
        Human review remains the final decision layer.
        </span>
    </div>
    """, unsafe_allow_html=True)

st.markdown(
    """
<div class="hero-title-block"><div class="hero-eyebrow">◈ WELFARE INTELLIGENCE / PS 26186</div><div class="hero-main-title">AI-POWERED<br>PERSONNEL WELFARE<br><span>RISK ASSESSMENT</span></div><div class="hero-description">Early-warning intelligence for human-led welfare decisions</div><div class="hero-meta"><span>PS 26186</span><span>● INTERNAL SCREENING PROTOTYPE</span><span>● SYNTHETIC DATASET</span><span>● EARLY-WARNING SUPPORT</span></div></div>
    """,
    unsafe_allow_html=True
)

tabs = st.tabs([
    "◈ COMMAND OVERVIEW",
    "◉ PERSONNEL ASSESSMENT",
    "◎ AI EXPLAINABILITY",
    "◇ WHAT-IF SIMULATOR",
    "▣ UNIT INTELLIGENCE"
])

# ---------- Overview ----------
with tabs[0]:
    st.subheader("The idea in one minute")
    st.markdown("""
    <div class="demo-note">
    <b>Scenario:</b> A personnel member has extended deployment, high duty workload,
    a long leave gap, increasing fatigue and self-reported stress.
    The system looks for the combined pattern early and supports a human-led welfare response.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Simple theory")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Organizational signals", "HR + workload")
    c2.metric("Affective signals", "Voluntary wellness")
    c3.metric("AI output", "Risk + Why")
    c4.metric("Action", "Human review")

    st.code(
        "HR / Workload + Voluntary Wellness\n"
        "                ↓\n"
        "        Privacy & Access Control\n"
        "                ↓\n"
        "         Feature Engineering\n"
        "                ↓\n"
        "      Affective Computing Layer\n"
        "                ↓\n"
        "            AI / ML Model\n"
        "                ↓\n"
        "       Risk + Explainability\n"
        "                ↓\n"
        "       Welfare Recommendation\n"
        "                ↓\n"
        "           Human Review",
        language="text"
    )

    st.markdown("### Key principle")
    st.success("Predict early • Support responsibly • Protect privacy")

# ---------- Assessment ----------
with tabs[1]:

    st.markdown('<div class="section-kicker">AI SCREENING MODULE</div>',
                unsafe_allow_html=True)

    st.markdown("# Personnel Assessment")

    st.markdown("""
    <div class="demo-note">
        <b>Objective:</b> Combine operational, wellness and affective signals
        to identify an early welfare-risk pattern for authorized human review.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("Select a synthetic Personnel ID. The values below are retrieved from the included population dataset.")

    current_id = st.session_state.get("selected_personnel", "P-0002")
    record = data[data["personnel_id"] == current_id].iloc[0]

    st.markdown(
        f"**Personnel:** `{record['personnel_id']}`  •  **Unit:** `{record['unit_id']}`"
    )

    defaults = {
        "deployment": int(record["deployment_days"]),
        "duty": int(record["duty_load"]),
        "consecutive": int(record["consecutive_duty_days"]),
        "leave": int(record["leave_gap_days"]),
        "training": int(record["training_load"]),
        "transfer": bool(record["transfer_recent"]),
        "stress": int(record["stress_score"]),
        "fatigue": int(record["fatigue_score"]),
        "sleep": int(record["sleep_quality"])
    }

    a,b,c = st.columns(3)
    with a:
        deployment = st.slider("Deployment duration (days)", 5, 120, defaults["deployment"])
        duty = st.slider("Duty workload (0–100)", 0, 100, defaults["duty"])
        consecutive = st.slider("Consecutive duty days", 1, 15, defaults["consecutive"])
    with b:
        leave_gap = st.slider("Leave gap (days)", 5, 120, defaults["leave"])
        training = st.slider("Training load (0–100)", 0, 100, defaults["training"])
        transfer = st.checkbox("Recent transfer", defaults["transfer"])
    with c:
        stress = st.slider("Self-reported stress (1–10)", 1, 10, defaults["stress"])
        fatigue = st.slider("Fatigue (1–10)", 1, 10, defaults["fatigue"])
        sleep = st.slider("Sleep quality (1–10)", 1, 10, defaults["sleep"])

    st.markdown('<div class="section-kicker">01 • OPERATIONAL LOAD</div>',
            unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">02 • WELLNESS SIGNALS</div>',
            unsafe_allow_html=True)
    st.markdown("### 🧠 Voluntary Affective Signal")

    st.caption(
    "Optional personnel-entered text. The prototype extracts transparent "
    "stress and fatigue signals for demonstration."
    )
    text = st.text_area(
        "Optional wellness note",
        "I am feeling exhausted. The deployment has been difficult and I have not been sleeping well.",
        height=90
    )

    if st.button(
    "✦ RUN AI WELFARE ASSESSMENT",
    type="primary",
    use_container_width=True
):
        row = pd.DataFrame([{
            "deployment_days":deployment, "duty_load":duty,
            "consecutive_duty_days":consecutive, "leave_gap_days":leave_gap,
            "training_load":training, "transfer_recent":int(transfer),
            "stress_score":stress, "fatigue_score":fatigue, "sleep_quality":sleep
        }])
        score = float(np.clip(model.predict(row[FEATURES])[0], 0, 100))
        band, icon = risk_band(score)
        affect, sh, fh = affective_text_analysis(text)

        st.session_state["assessment"] = row
        st.session_state["assessment_personnel_id"] = current_id
        st.session_state["score"] = score
        st.session_state["band"] = band
        st.session_state["affect"] = affect
        st.session_state["text"] = text

    if "assessment" in st.session_state:

        score = st.session_state["score"]
        band = st.session_state["band"]
        affect = st.session_state["affect"]

        icon = risk_band(score)[1]

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("""
        <div class="section-kicker">03 • AI ASSESSMENT OUTPUT</div>
        """, unsafe_allow_html=True)

        st.markdown("## Assessment Complete")

        r1, r2, r3 = st.columns(3)

        with r1:
            st.markdown(f"""
            <div class="risk-result">
                <div class="risk-label">AI WELFARE RISK</div>
                <div class="risk-number">{score:.0f}<span style="font-size:1rem;color:#718aa0;"> / 100</span></div>
                <div style="color:#ff5c6c;font-weight:700;margin-top:7px;">
                    {icon} {band.upper()}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with r2:
            st.markdown(f"""
            <div class="risk-result">
                <div class="risk-label">AFFECTIVE SIGNAL</div>
                <div class="risk-number" style="font-size:2rem;">
                    {affect}
                </div>
                <div class="risk-label">
                    voluntary wellness text
                </div>
            </div>
            """, unsafe_allow_html=True)

        with r3:
            st.markdown("""
            <div class="risk-result">
                <div class="risk-label">RECOMMENDED WORKFLOW</div>
                <div class="risk-number" style="font-size:2rem;">
                    HUMAN
                </div>
                <div style="color:#32d6e8;font-weight:700;">
                    REVIEW REQUIRED
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("""
        <div class="privacy-note">
            <b>🛡️ HUMAN-IN-THE-LOOP PRINCIPLE</b><br>
            <span style="color:#91a8bd;">
            AI identifies patterns and provides decision support.
            It does not make medical, disciplinary or employment decisions.
            </span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### Recommended Welfare Response")

        recs = recommendations(score)

        cols = st.columns(2)

        for i, rec in enumerate(recs):
            cols[i % 2].markdown(
                f"""
                <div class="welfare-card" style="margin-bottom:10px;padding:14px;">
                    <span style="color:#35d39a;font-size:1.1rem;">✓</span>
                    <span style="margin-left:8px;">{rec}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

# ---------- Explainability ----------
with tabs[2]:
    st.subheader("2. Why did the AI produce this result?")
    if "assessment" not in st.session_state:
        st.warning("Run the Assessment first.")
    else:
        row = st.session_state["assessment"]
        score = st.session_state["score"]
        band = st.session_state["band"]

        importance = pd.Series(model.feature_importances_, index=FEATURES)
        values = row.iloc[0][FEATURES].astype(float)
        ranges = pd.Series({
            "deployment_days":120, "duty_load":100, "consecutive_duty_days":15,
            "leave_gap_days":120, "training_load":100, "transfer_recent":1,
            "stress_score":10, "fatigue_score":10, "sleep_quality":10
        })
        contribution = importance * (values / ranges)
        contribution["sleep_quality"] *= 0.7
        display = contribution.abs().sort_values(ascending=False).head(6)
        display.index = [LABELS[x] for x in display.index]

        st.metric("Current AI assessment", f"{score:.0f} / 100 — {band}")

        fig, ax = plt.subplots(figsize=(8, 3.8))
        fig.patch.set_facecolor("#0c1929")
        ax.set_facecolor("#0c1929")

        ax.barh(display.index[::-1], display.values[::-1])

        ax.set_xlabel("Relative contribution (prototype)")
        ax.set_title("Top contributing indicators")

        ax.tick_params(colors="#9ab0c2")
        ax.xaxis.label.set_color("#9ab0c2")
        ax.yaxis.label.set_color("#9ab0c2")
        ax.title.set_color("#e8f1f8")
        st.pyplot(fig, clear_figure=True)

        st.markdown("### Affective Computing")
        affect = st.session_state.get("affect", "Not analyzed")
        st.info(
            f"Voluntary text signal: **{affect}**. "
            "The prototype uses a transparent keyword-based demonstration layer. "
            "A production system would require validated domain models, consent, governance and security."
        )

        st.markdown("### Human-in-the-loop")
        st.success("The AI surfaces a risk pattern and contributing factors. An authorized welfare professional decides whether support is appropriate.")

# ---------- What-if ----------
with tabs[3]:

    st.markdown('<div class="section-kicker">SCENARIO SIMULATION ENGINE</div>',
                unsafe_allow_html=True)

    st.markdown("# What-if Risk Simulator")

    st.markdown("""
    <div class="demo-note">
        <b>Question:</b> What happens to estimated welfare risk if
        operational strain is reduced or wellness conditions improve?
    </div>
    """, unsafe_allow_html=True)
    st.caption("Change the conditions and show that the model's estimated risk changes.")

    if "assessment" in st.session_state:
        base = st.session_state["assessment"].iloc[0]
        vals = {k: int(base[k]) for k in FEATURES}
    else:
        vals = {"deployment_days":82,"duty_load":82,"consecutive_duty_days":11,"leave_gap_days":74,
                "training_load":55,"transfer_recent":1,"stress_score":7,"fatigue_score":7,"sleep_quality":5}

    x,y = st.columns(2)
    with x:
        wd = st.slider("Deployment", 5, 120, vals["deployment_days"], key="what_dep")
        wload = st.slider("Duty workload", 0, 100, vals["duty_load"], key="what_duty")
        wcon = st.slider("Consecutive duty", 1, 15, vals["consecutive_duty_days"], key="what_con")
        wleave = st.slider("Leave gap", 5, 120, vals["leave_gap_days"], key="what_leave")
    with y:
        wtrain = st.slider("Training load", 0, 100, vals["training_load"], key="what_train")
        wtrans = st.checkbox("Recent transfer", bool(vals["transfer_recent"]), key="what_trans")
        wstress = st.slider("Stress", 1, 10, vals["stress_score"], key="what_stress")
        wfatigue = st.slider("Fatigue", 1, 10, vals["fatigue_score"], key="what_fatigue")
        wsleep = st.slider("Sleep quality", 1, 10, vals["sleep_quality"], key="what_sleep")

    whatif = pd.DataFrame([{
        "deployment_days":wd, "duty_load":wload, "consecutive_duty_days":wcon,
        "leave_gap_days":wleave, "training_load":wtrain, "transfer_recent":int(wtrans),
        "stress_score":wstress, "fatigue_score":wfatigue, "sleep_quality":wsleep
    }])
    score = float(np.clip(model.predict(whatif[FEATURES])[0], 0, 100))
    band, icon = risk_band(score)

    # Compare against baseline assessment
    if "assessment" in st.session_state:
        baseline_score = float(st.session_state["score"])
    else:
        baseline_score = score

    delta = score - baseline_score

    st.markdown("### Projected AI Assessment")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="risk-result">
            <div class="risk-label">CURRENT / BASELINE</div>
            <div class="risk-number">{baseline_score:.0f}</div>
            <div class="risk-label">AI welfare risk</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="risk-result">
            <div class="risk-label">PROJECTED SCENARIO</div>
            <div class="risk-number">{score:.0f}</div>
            <div style="color:#32d6e8;font-weight:700;">
                {icon} {band.upper()}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c3:

        if delta < 0:
            change_text = f"↓ {abs(delta):.1f} points"
            change_color = "#35d39a"
        elif delta > 0:
            change_text = f"↑ {abs(delta):.1f} points"
            change_color = "#ff5c6c"
        else:
            change_text = "NO CHANGE"
            change_color = "#8da3b8"

        st.markdown(f"""
        <div class="risk-result">
            <div class="risk-label">RISK CHANGE</div>
            <div class="risk-number" style="color:{change_color};">
                {change_text}
            </div>
            <div class="risk-label">vs baseline</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.info(
        "💡 Demo move: reduce duty workload and fatigue, "
        "then increase sleep quality. The projected AI score should respond."
    )

    st.markdown(
        "**Demo tip:** lower duty workload/stress/fatigue or increase "
        "sleep quality to illustrate a lower estimated risk."
    )

# ---------- Unit Dashboard ----------
with tabs[4]:

    st.markdown('<div class="section-kicker">POPULATION INTELLIGENCE</div>',
                unsafe_allow_html=True)

    st.markdown("# Unit Welfare Intelligence")

    st.markdown("""
    <div class="demo-note">
        <b>Command-level view:</b> Aggregate trends help authorized welfare
        teams identify units where additional human attention may be useful.
    </div>
    """, unsafe_allow_html=True)
    st.caption("Aggregate population view for authorized human/command review • 800 synthetic personnel • 8 synthetic units")

    # Population metrics
    counts = data["risk_label"].value_counts().reindex(["Low","Moderate","Elevated"]).fillna(0)
    total = len(data)
    avg_risk = float(data["risk_score"].mean())
    avg_stress = float(data["stress_score"].mean())
    avg_fatigue = float(data["fatigue_score"].mean())
    avg_workload = float(data["duty_load"].mean())
    avg_sleep = float(data["sleep_quality"].mean())

    k1,k2,k3,k4 = st.columns(4)
    k1.metric("👥 Personnel", f"{total:,}")
    k2.metric("🟢 Low Risk", f"{int(counts['Low'])}", f"{counts['Low']/total*100:.1f}%")
    k3.metric("🟠 Moderate Risk", f"{int(counts['Moderate'])}", f"{counts['Moderate']/total*100:.1f}%")
    k4.metric("🔴 Elevated Risk", f"{int(counts['Elevated'])}", f"{counts['Elevated']/total*100:.1f}%")

    k5,k6,k7,k8 = st.columns(4)
    k5.metric("Average AI Risk", f"{avg_risk:.1f}/100")
    k6.metric("Average Stress", f"{avg_stress:.1f}/10")
    k7.metric("Average Fatigue", f"{avg_fatigue:.1f}/10")
    k8.metric("Average Workload", f"{avg_workload:.1f}/100")

    st.divider()

    # Unit-level aggregation
    unit_summary = data.groupby("unit_id").agg(
        personnel=("personnel_id","count"),
        avg_risk=("risk_score","mean"),
        elevated=("risk_label", lambda x: (x=="Elevated").sum()),
        moderate=("risk_label", lambda x: (x=="Moderate").sum()),
        avg_stress=("stress_score","mean"),
        avg_fatigue=("fatigue_score","mean"),
        avg_workload=("duty_load","mean"),
        avg_sleep=("sleep_quality","mean"),
        avg_deployment=("deployment_days","mean")
    ).reset_index()

    unit_summary["elevated_pct"] = unit_summary["elevated"] / unit_summary["personnel"] * 100
    unit_summary["attention_index"] = (
        unit_summary["avg_risk"] * 0.50 +
        unit_summary["avg_stress"] * 5 * 0.20 +
        unit_summary["avg_fatigue"] * 5 * 0.15 +
        unit_summary["avg_workload"] * 0.15
    )
    unit_summary = unit_summary.sort_values("avg_risk", ascending=False)

    # Insight callout
    top_unit = unit_summary.iloc[0]
    st.markdown(
        f"### 🚨 Population Insight: **{top_unit['unit_id']}** currently has the highest "
        f"average welfare-risk score (**{top_unit['avg_risk']:.1f}/100**)."
    )
    st.info(
        f"Leading population indicators in {top_unit['unit_id']}: "
        f"workload {top_unit['avg_workload']:.0f}/100, stress {top_unit['avg_stress']:.1f}/10, "
        f"fatigue {top_unit['avg_fatigue']:.1f}/10 and average deployment "
        f"{top_unit['avg_deployment']:.0f} days. These are screening indicators for authorized human review."
    )

# ============================================================
# UNIT INTELLIGENCE — VISUAL ANALYTICS
# ============================================================

# ---------- Row 1: Unit Risk + Elevated Risk ----------
with tabs[4]:
    left, right = st.columns(2)

    # ---- Chart 1: Average Risk by Unit ----
    with left:

        st.markdown("### 🏢 Unit Risk Comparison")

        # Prepare chart data
        risk_plot = unit_summary.sort_values("avg_risk", ascending=True)

        fig, ax = plt.subplots(figsize=(7, 4))

        fig.patch.set_facecolor("#0c1929")
        ax.set_facecolor("#0c1929")

        ax.barh(
        risk_plot["unit_id"],
        risk_plot["avg_risk"],
        color="#32d6e8",
        alpha=0.85
    )

        ax.set_xlabel("Average AI welfare risk (0–100)")
        ax.set_title("Average Risk by Unit")
        ax.set_xlim(0, 100)

        ax.tick_params(colors="#9ab0c2")
        ax.xaxis.label.set_color("#9ab0c2")
        ax.yaxis.label.set_color("#9ab0c2")
        ax.title.set_color("#e8f1f8")

        for spine in ax.spines.values():
            spine.set_color("#1d344d")

        st.pyplot(fig, clear_figure=True)


    # ---- Chart 2: Elevated Risk Concentration ----
    with right:

        st.markdown("### 🔴 Elevated-Risk Concentration")

        # Prepare chart data
        elevated_plot = unit_summary.sort_values(
            "elevated_pct",
            ascending=True
        )

        fig, ax = plt.subplots(figsize=(7, 4))

        fig.patch.set_facecolor("#0c1929")
        ax.set_facecolor("#0c1929")

        ax.barh(
        elevated_plot["unit_id"],
        elevated_plot["elevated_pct"],
        color="#ff5c6c",
        alpha=0.80
    )

        ax.set_xlabel("Elevated personnel (%)")
        ax.set_title("Personnel in Elevated Category")
        ax.set_xlim(0, 100)

        ax.tick_params(colors="#9ab0c2")
        ax.xaxis.label.set_color("#9ab0c2")
        ax.yaxis.label.set_color("#9ab0c2")
        ax.title.set_color("#e8f1f8")

        for spine in ax.spines.values():
            spine.set_color("#1d344d")

        st.pyplot(fig, clear_figure=True)


    # ---------- Row 2: Risk Drivers + Workload/Risk ----------
    left, right = st.columns(2)


    # ---- Chart 3: Population Risk Drivers ----
    with left:

        st.markdown("### 🧠 Population Risk Drivers")

        driver_values = pd.Series({
            "Workload": data["duty_load"].mean() / 100,
            "Deployment": data["deployment_days"].mean() / 120,
            "Fatigue": data["fatigue_score"].mean() / 10,
            "Stress": data["stress_score"].mean() / 10,
            "Leave gap": data["leave_gap_days"].mean() / 120,
            "Poor sleep": (10 - data["sleep_quality"].mean()) / 9,
            "Consecutive duty": data["consecutive_duty_days"].mean() / 15
        }).sort_values()

        fig, ax = plt.subplots(figsize=(7, 4))

        fig.patch.set_facecolor("#0c1929")
        ax.set_facecolor("#0c1929")

        ax.barh(
        driver_values.index,
        driver_values.values,
        color="#32d6e8",
        alpha=0.80
    )

        ax.set_xlabel("Relative population signal")
        ax.set_title("Leading Welfare Indicators")

        ax.tick_params(colors="#9ab0c2")
        ax.xaxis.label.set_color("#9ab0c2")
        ax.yaxis.label.set_color("#9ab0c2")
        ax.title.set_color("#e8f1f8")

        for spine in ax.spines.values():
            spine.set_color("#1d344d")

        st.pyplot(fig, clear_figure=True)


    # ---- Chart 4: Workload vs Welfare Risk ----
    with right:

        st.markdown("### 📈 Workload vs Welfare Risk")

        # Use a sample so the visualization remains clean
        plot_scatter = data.sample(
            min(300, len(data)),
            random_state=1
        ).copy()

        # Create risk bands from the existing risk score
        plot_scatter["risk_band"] = plot_scatter["risk_score"].apply(
            lambda x: risk_band(x)[0]
        )

        fig, ax = plt.subplots(figsize=(7, 4))

        fig.patch.set_facecolor("#0c1929")
        ax.set_facecolor("#0c1929")

        for label, subset in plot_scatter.groupby("risk_band"):

            ax.scatter(
                subset["duty_load"],
                subset["risk_score"],
                alpha=0.40,
                s=24,
                label=label
            )

        ax.set_xlabel("Duty workload")
        ax.set_ylabel("AI welfare risk")
        ax.set_title("Population Pattern: Workload vs Risk")

        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)

        ax.tick_params(colors="#9ab0c2")
        ax.xaxis.label.set_color("#9ab0c2")
        ax.yaxis.label.set_color("#9ab0c2")
        ax.title.set_color("#e8f1f8")

        for spine in ax.spines.values():
            spine.set_color("#1d344d")

        legend = ax.legend()

        if legend:
            for text in legend.get_texts():
                text.set_color("#9ab0c2")

        st.pyplot(fig, clear_figure=True)


    # ============================================================
    # WELFARE ATTENTION PRIORITIES
    # ============================================================

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="section-kicker">COMMAND PRIORITY QUEUE</div>',
        unsafe_allow_html=True
    )

    st.markdown("### 🎯 Welfare Attention Priorities")

    priority = unit_summary.head(3).copy()
    priority["priority"] = [
        "Priority 1",
        "Priority 2",
        "Priority 3"
    ]

    for _, r in priority.iterrows():

        c1, c2, c3, c4 = st.columns([1.2, 1.2, 1.4, 4])

        c1.markdown(
            f"**{r['priority']}**"
        )

        c2.markdown(
            f"**{r['unit_id']}**"
        )

        c3.metric(
            "Avg risk",
            f"{r['avg_risk']:.1f}"
        )

        c4.write(
            f"Elevated: **{r['elevated_pct']:.1f}%** • "
            f"Workload: {r['avg_workload']:.0f}/100 • "
            f"Stress: {r['avg_stress']:.1f}/10 • "
            f"Fatigue: {r['avg_fatigue']:.1f}/10 → "
            f"**Consider authorized welfare review**"
        )


    # ============================================================
    # UNIT SUMMARY TABLE
    # ============================================================

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="section-kicker">UNIT-WIDE SNAPSHOT</div>',
        unsafe_allow_html=True
    )

    st.markdown("### 📋 Unit Summary")

    summary_display = unit_summary[[
        "unit_id",
        "personnel",
        "avg_risk",
        "elevated",
        "elevated_pct",
        "avg_workload",
        "avg_stress",
        "avg_fatigue",
        "avg_sleep"
    ]].copy()

    summary_display.columns = [
        "Unit",
        "Personnel",
        "Avg Risk",
        "Elevated",
        "Elevated %",
        "Avg Workload",
        "Avg Stress",
        "Avg Fatigue",
        "Avg Sleep"
    ]

    st.dataframe(
        summary_display.style.format({
            "Avg Risk": "{:.1f}",
            "Elevated %": "{:.1f}%",
            "Avg Workload": "{:.1f}",
            "Avg Stress": "{:.1f}",
            "Avg Fatigue": "{:.1f}",
            "Avg Sleep": "{:.1f}"
        }),
        width="stretch",
        hide_index=True
    )


    # ---------- Command-level message ----------
    st.info(
        "◈ COMMAND-LEVEL PRINCIPLE\n\n"
        "Use aggregate trends to identify where authorized welfare attention "
        "may be useful. Individual sensitive wellness details remain within "
        "the appropriate human-led welfare workflow."
    )

st.divider()

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        padding:22px 10px;
        color:#8da3b8;
        font-size:0.82rem;
        line-height:1.8;
    ">
        <strong style="color:#e8f1f8;">
            WELFARE INTELLIGENCE • PS 26186
        </strong>
        <br>
        AI assists. Humans decide.
        &nbsp;•&nbsp;
        Synthetic demonstration data
        &nbsp;•&nbsp;
        Privacy-aware prototype
        <br><br>
        <span style="color:#60778c;">
            Not for clinical diagnosis, disciplinary action or
            autonomous personnel decisions.
        </span>
    </div>
    """,
    unsafe_allow_html=True
)
