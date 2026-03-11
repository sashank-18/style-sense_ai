import streamlit as st
import requests
import time

st.set_page_config(
    page_title="StyleSense AI",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── MASTER CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;0,700;1,400&family=DM+Sans:wght@300;400;500;600&family=Space+Mono&display=swap');

:root {
    --navy:      #060D1F;
    --navy-mid:  #0D1F3C;
    --navy-soft: #132847;
    --gold:      #C9A84C;
    --gold-lt:   #E8C86D;
    --gold-dim:  #9A7A34;
    --cream:     #F5F0E8;
    --cream-lt:  #FBF8F2;
    --pearl:     #EDEAE2;
    --ink:       #1A1F2E;
    --muted:     #6B7280;
    --radius:    14px;
    --radius-lg: 20px;
}

* { box-sizing: border-box; }
html, body { scroll-behavior: smooth; }

.stApp {
    background: var(--cream-lt);
    font-family: 'DM Sans', sans-serif;
    color: var(--ink);
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, var(--navy) 0%, var(--navy-mid) 60%, #0A1628 100%) !important;
    border-right: 1px solid rgba(201,168,76,0.15) !important;
    min-width: 260px !important;
}
section[data-testid="stSidebar"] > div { padding: 0 !important; }

.sb-brand {
    padding: 2.5rem 1.8rem 1.5rem;
    border-bottom: 1px solid rgba(201,168,76,0.12);
    text-align: center;
}
.sb-logo {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2rem;
    font-weight: 700;
    color: var(--gold-lt) !important;
    letter-spacing: 0.04em;
    line-height: 1.1;
    margin: 0;
}
.sb-tagline {
    font-size: 0.72rem;
    color: rgba(232,200,109,0.55);
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin-top: 0.3rem;
}
.sb-nav-label {
    font-size: 0.62rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: rgba(255,255,255,0.25);
    padding: 1.5rem 1.8rem 0.5rem;
    font-family: 'Space Mono', monospace;
}

/* ── Sidebar Radio ── */
[data-testid="stSidebar"] .stRadio > label { display: none !important; }
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 4px;
    padding: 0.4rem 1rem 1rem;
}
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label {
    background: transparent;
    border: 1px solid transparent;
    border-radius: var(--radius);
    padding: 0.85rem 1.2rem;
    cursor: pointer;
    transition: all 0.25s cubic-bezier(0.4,0,0.2,1);
    display: flex;
    align-items: center;
    position: relative;
    overflow: hidden;
}
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    background: var(--gold);
    border-radius: 0 2px 2px 0;
    transform: scaleY(0);
    transition: transform 0.25s ease;
}
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label > div:first-child { display: none; }
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label p {
    margin: 0 !important;
    font-size: 0.95rem;
    font-weight: 500;
    color: rgba(255,255,255,0.6) !important;
    transition: color 0.25s;
}
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label:hover {
    background: rgba(201,168,76,0.08);
    border-color: rgba(201,168,76,0.2);
}
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label:hover p { color: var(--gold-lt) !important; }
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label[aria-checked="true"] {
    background: linear-gradient(90deg, rgba(201,168,76,0.15) 0%, rgba(201,168,76,0.04) 100%);
    border-color: rgba(201,168,76,0.35);
}
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label[aria-checked="true"]::before { transform: scaleY(1); }
[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label[aria-checked="true"] p {
    color: var(--gold-lt) !important;
    font-weight: 600;
}

.sb-footer {
    padding: 1.5rem 1.8rem;
    border-top: 1px solid rgba(201,168,76,0.1);
    margin-top: 2rem;
}
.sb-footer p { font-size: 0.72rem; color: rgba(255,255,255,0.25) !important; line-height: 1.6; }

/* ── Main ── */
.block-container { padding: 2.5rem 3rem !important; max-width: 1200px; }

.page-header {
    margin-bottom: 2.5rem;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid var(--pearl);
    position: relative;
}
.page-header::after {
    content: '';
    position: absolute;
    bottom: -1px; left: 0;
    width: 60px; height: 2px;
    background: var(--gold);
}
.page-header h1 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 2.8rem !important;
    font-weight: 700 !important;
    color: var(--navy) !important;
    letter-spacing: -0.01em;
    line-height: 1.1;
    margin-bottom: 0.5rem;
}
.page-header p { font-size: 1rem; color: var(--muted); max-width: 600px; line-height: 1.6; margin: 0; }
.gold-dot { color: var(--gold); }

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, var(--gold) 0%, var(--gold-dim) 100%) !important;
    color: var(--navy) !important;
    border: none !important;
    border-radius: var(--radius) !important;
    padding: 0.7rem 1.8rem !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.03em !important;
    transition: all 0.3s cubic-bezier(0.4,0,0.2,1) !important;
    box-shadow: 0 4px 16px rgba(201,168,76,0.3) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(201,168,76,0.45) !important;
    background: linear-gradient(135deg, var(--gold-lt) 0%, var(--gold) 100%) !important;
}
.stButton > button:active {
    transform: translateY(0px) !important;
    box-shadow: 0 2px 8px rgba(201,168,76,0.25) !important;
}

/* ── Cards ── */
.card {
    background: #fff;
    border-radius: var(--radius-lg);
    padding: 2rem;
    box-shadow: 0 2px 16px rgba(6,13,31,0.06), 0 0 0 1px rgba(6,13,31,0.04);
    transition: box-shadow 0.3s ease, transform 0.3s ease;
    margin-bottom: 1.5rem;
}
.card:hover { box-shadow: 0 8px 40px rgba(6,13,31,0.1); transform: translateY(-2px); }

.rec-card {
    background: #fff;
    border-radius: var(--radius-lg);
    padding: 2.5rem;
    margin-top: 1.5rem;
    box-shadow: 0 4px 30px rgba(6,13,31,0.08);
    border: 1px solid var(--pearl);
    position: relative;
    overflow: hidden;
}
.rec-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    background: linear-gradient(90deg, var(--gold), var(--gold-lt), var(--gold-dim));
}
.rec-card h1,.rec-card h2,.rec-card h3 { font-family: 'Cormorant Garamond', serif !important; color: var(--navy) !important; }
.rec-card p,.rec-card li { color: var(--ink) !important; line-height: 1.75; font-size: 1rem; }
.rec-card strong { color: var(--gold-dim) !important; }
.rec-card a { color: var(--gold-dim) !important; font-weight: 600; }
.rec-card code { background: var(--cream); padding: 2px 8px; border-radius: 6px; font-family: 'Space Mono', monospace; font-size: 0.85em; }

/* ── FIX: Streamlit wraps each st.markdown() in its own container div,
   so AI output text is never a DOM child of .rec-card.
   Target Streamlit's markdown containers directly to force black text. ── */

/* All markdown containers in the main content area */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] td,
[data-testid="stMarkdownContainer"] th {
    color: #1A1F2E !important;
}
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] h5 {
    color: #060D1F !important;
    font-family: 'Cormorant Garamond', serif !important;
}
[data-testid="stMarkdownContainer"] strong {
    color: #9A7A34 !important;
}
[data-testid="stMarkdownContainer"] a {
    color: #9A7A34 !important;
    font-weight: 600;
    text-decoration: underline;
}
[data-testid="stMarkdownContainer"] code {
    background: #F5F0E8 !important;
    color: #1A1F2E !important;
    padding: 2px 8px;
    border-radius: 6px;
    font-family: 'Space Mono', monospace;
    font-size: 0.85em;
}
[data-testid="stMarkdownContainer"] blockquote {
    border-left: 3px solid #C9A84C;
    padding-left: 1rem;
    color: #6B7280 !important;
}
[data-testid="stMarkdownContainer"] hr {
    border-color: #EDEAE2 !important;
}
/* Sidebar markdown should stay light — undo the override */
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span {
    color: rgba(255,255,255,0.25) !important;
}

.stat-row { display: flex; gap: 1rem; margin-bottom: 2rem; flex-wrap: wrap; }
.stat-pill {
    background: var(--cream);
    border: 1px solid var(--pearl);
    border-radius: 50px;
    padding: 0.4rem 1rem;
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--navy);
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
}
.stat-pill span { color: var(--gold-dim); }

.stFileUploader > div {
    border: 2px dashed var(--pearl) !important;
    background: var(--cream-lt) !important;
    border-radius: var(--radius-lg) !important;
    transition: border-color 0.25s;
}
.stFileUploader > div:hover { border-color: var(--gold) !important; }

.stTextInput > div > div > input, .stTextArea textarea {
    border: 1.5px solid var(--pearl) !important;
    border-radius: var(--radius) !important;
    padding: 0.75rem 1rem !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.95rem !important;
    background: #fff !important;
    color: var(--ink) !important;
    transition: border-color 0.2s, box-shadow 0.2s;
}
.stTextInput > div > div > input:focus, .stTextArea textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 3px rgba(201,168,76,0.12) !important;
    outline: none !important;
}
.stTextInput label, .stTextArea label { font-weight: 600 !important; color: var(--ink) !important; }

.chip {
    display: inline-block;
    background: var(--cream);
    border: 1px solid var(--pearl);
    border-radius: 50px;
    padding: 0.3rem 0.85rem;
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--navy);
    margin: 0.2rem;
    cursor: pointer;
    transition: all 0.2s;
}
.chip:hover { background: var(--gold); color: var(--navy); border-color: var(--gold); }

.stAlert { border-radius: var(--radius) !important; }
.stImage img { border-radius: var(--radius) !important; box-shadow: 0 4px 20px rgba(6,13,31,0.12) !important; }
hr { border: none !important; border-top: 1px solid var(--pearl) !important; margin: 2rem 0 !important; }

.tryon-result {
    background: linear-gradient(135deg, var(--navy) 0%, var(--navy-mid) 100%);
    border-radius: var(--radius-lg);
    padding: 2.5rem;
    border: 1px solid rgba(201,168,76,0.25);
    margin-top: 1.5rem;
    position: relative;
    overflow: hidden;
}
.tryon-result::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, var(--gold), var(--gold-lt));
}
.tryon-result h3 { font-family: 'Cormorant Garamond', serif !important; color: var(--cream-lt) !important; font-size: 1.5rem !important; }
.tryon-result p { color: rgba(245,240,232,0.8) !important; }
.tryon-result strong { color: var(--gold-lt) !important; }

.wardrobe-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
    gap: 1rem;
    margin-top: 1rem;
}
.wardrobe-item {
    background: #fff;
    border-radius: var(--radius);
    padding: 1rem;
    border: 1px solid var(--pearl);
    text-align: center;
    transition: all 0.25s;
    cursor: pointer;
}
.wardrobe-item:hover { border-color: var(--gold); box-shadow: 0 4px 20px rgba(201,168,76,0.15); transform: translateY(-3px); }
.wardrobe-item .item-icon { font-size: 2.5rem; margin-bottom: 0.5rem; }
.wardrobe-item .item-name { font-size: 0.8rem; font-weight: 600; color: var(--navy); }
.wardrobe-item .item-tag { font-size: 0.7rem; color: var(--muted); margin-top: 0.2rem; }

.section-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--navy);
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-title::after { content: ''; flex: 1; height: 1px; background: var(--pearl); margin-left: 1rem; }

.feature-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1.5rem;
    margin: 2.5rem 0;
}
.feature-card {
    background: #fff;
    border-radius: var(--radius-lg);
    padding: 2rem;
    border: 1px solid var(--pearl);
    transition: all 0.3s cubic-bezier(0.4,0,0.2,1);
    position: relative;
    overflow: hidden;
    cursor: default;
}
.feature-card::before {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, var(--gold), var(--gold-lt));
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 0.35s ease;
}
.feature-card:hover { box-shadow: 0 16px 48px rgba(6,13,31,0.1); transform: translateY(-4px); }
.feature-card:hover::before { transform: scaleX(1); }
.feature-card .fc-icon { font-size: 2.2rem; margin-bottom: 1rem; }
.feature-card h3 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 1.35rem !important;
    font-weight: 700 !important;
    color: var(--navy) !important;
    margin-bottom: 0.5rem;
}
.feature-card p { font-size: 0.88rem; color: var(--muted); line-height: 1.6; margin: 0; }

.hero {
    background: linear-gradient(135deg, var(--navy) 0%, var(--navy-soft) 60%, #1a3a5c 100%);
    border-radius: var(--radius-lg);
    padding: 4.5rem 3.5rem;
    position: relative;
    overflow: hidden;
    margin-bottom: 3rem;
}
.hero::before {
    content: '✦';
    position: absolute;
    font-size: 20rem;
    color: rgba(201,168,76,0.04);
    right: -3rem; top: -5rem;
    line-height: 1;
    pointer-events: none;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, var(--gold), transparent);
}
.hero-eyebrow {
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 1.25rem;
}
.hero h1 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 4rem !important;
    font-weight: 700 !important;
    color: var(--cream-lt) !important;
    line-height: 1.08 !important;
    margin-bottom: 1.25rem;
}
.hero h1 em { color: var(--gold-lt); font-style: italic; }
.hero p { font-size: 1.05rem; color: rgba(245,240,232,0.65); max-width: 560px; line-height: 1.7; margin: 0; }

.color-dna {
    display: flex;
    border-radius: 10px;
    overflow: hidden;
    height: 48px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.12);
    margin: 1rem 0;
}
.color-strip { flex: 1; transition: flex 0.3s ease; }
.color-strip:hover { flex: 2; }

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--pearl); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: var(--gold-dim); }

@media (max-width: 768px) {
    .block-container { padding: 1.5rem !important; }
    .hero { padding: 2.5rem 1.5rem; }
    .hero h1 { font-size: 2.5rem !important; }
    .feature-grid { grid-template-columns: 1fr; }
}
</style>
""", unsafe_allow_html=True)

# ── CONFIG ────────────────────────────────────────────────────────────────────
API_BASE_URL = "http://127.0.0.1:8000"

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sb-brand">
        <p class="sb-logo">StyleSense</p>
        <p class="sb-tagline">AI Fashion Intelligence</p>
    </div>
    <div class="sb-nav-label">Navigate</div>
    """, unsafe_allow_html=True)

    nav_icons = {
        "🏠  Home":            "Home",
        "📸  Analyze Photo":   "Analyze Photo",
        "🌟  TrendSense":      "TrendSense",
        "👗  Outfit Try-On":   "Outfit Try-On",
        "🎨  Style DNA Quiz":  "Style DNA Quiz",
        "👔  My Wardrobe":     "My Wardrobe",
        "💬  AI Stylist Chat": "AI Stylist Chat",
    }
    selected_label = st.radio("nav", list(nav_icons.keys()), label_visibility="collapsed")
    selected_page  = nav_icons[selected_label]

    st.markdown("""
    <div class="sb-footer">
        <p>✦ StyleSense AI v2.0<br>Powered by Groq Vision<br>© 2025 StyleSense</p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: HOME
# ══════════════════════════════════════════════════════════════════════════════
if selected_page == "Home":
    st.markdown("""
    <div class="hero">
        <p class="hero-eyebrow">✦ AI-Powered Fashion Intelligence</p>
        <h1>Dress with<br><em>Precision & Grace</em></h1>
        <p>StyleSense fuses vision AI with trend intelligence to build a complete style ecosystem — personalized to you, powered by the world's best models.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">What You Can Do</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="feature-grid">
        <div class="feature-card"><div class="fc-icon">📸</div><h3>Analyze Photo</h3><p>Upload a portrait or outfit. Our Vision AI reads your color tone, texture, and body language to prescribe bespoke style recommendations.</p></div>
        <div class="feature-card"><div class="fc-icon">🌟</div><h3>TrendSense</h3><p>Ask anything fashion. Get 3 curated outfits for any aesthetic, event, or season — instantly linked to Amazon & Flipkart.</p></div>
        <div class="feature-card"><div class="fc-icon">👗</div><h3>Outfit Try-On</h3><p>Virtually layer recommended garments onto your silhouette. See it before you buy it.</p></div>
        <div class="feature-card"><div class="fc-icon">🎨</div><h3>Style DNA Quiz</h3><p>Answer 5 curated questions to unlock your personal style archetype and a tailored palette based on your personality.</p></div>
        <div class="feature-card"><div class="fc-icon">👔</div><h3>My Wardrobe</h3><p>Catalog your existing pieces, tag them by season, and let AI build complete outfits from what you already own.</p></div>
        <div class="feature-card"><div class="fc-icon">💬</div><h3>AI Stylist Chat</h3><p>Ask your personal AI stylist anything — from "what to wear to a gallery opening" to "how to style white sneakers."</p></div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="card" style="text-align:center"><div style="font-size:2.2rem;margin-bottom:0.5rem">10K+</div><div style="font-size:0.85rem;color:#6B7280;font-weight:600">Styles Analyzed</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card" style="text-align:center"><div style="font-size:2.2rem;margin-bottom:0.5rem">98%</div><div style="font-size:0.85rem;color:#6B7280;font-weight:600">Satisfaction Rate</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="card" style="text-align:center"><div style="font-size:2.2rem;margin-bottom:0.5rem">3s</div><div style="font-size:0.85rem;color:#6B7280;font-weight:600">Avg. Response Time</div></div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: ANALYZE PHOTO
# ══════════════════════════════════════════════════════════════════════════════
elif selected_page == "Analyze Photo":
    st.markdown("""
    <div class="page-header">
        <h1>Analyze Photo<span class="gold-dot"> ✦</span></h1>
        <p>Upload a portrait or clothing item. Vision AI detects color palette, undertone, texture, and body silhouette — then prescribes 3 bespoke outfits with live shopping links.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="stat-row"><div class="stat-pill">⚡ <span>~3s</span> analysis</div><div class="stat-pill">🎨 <span>Color palette</span> detection</div><div class="stat-pill">🛍️ <span>Amazon + Flipkart</span> links</div><div class="stat-pill">👤 <span>Body silhouette</span> reading</div></div>', unsafe_allow_html=True)

    col_upload, col_result = st.columns([1, 1.6], gap="large")

    # ── BUG FIX: all controls including the button live inside col_upload.
    # analyze_btn is initialised to False before the block so col_result can
    # safely reference it even when no image is uploaded yet.
    analyze_btn = False

    with col_upload:
        st.markdown('<div class="section-title" style="font-size:1.1rem">Upload Image</div>', unsafe_allow_html=True)
        uploaded_image = st.file_uploader(
            "Drop your photo here",
            type=["jpg", "png", "jpeg"],
            key="analyze_upload",
            label_visibility="collapsed",
        )

        if uploaded_image:
            st.image(uploaded_image, caption="Your uploaded image", use_column_width=True)
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("**Analysis focus:**")
            focus = st.multiselect(
                "Choose what to analyze",
                ["Color Palette", "Outfit Recommendations", "Body Silhouette", "Occasion Styling", "Seasonal Palette"],
                default=["Color Palette", "Outfit Recommendations"],
                label_visibility="collapsed",
            )
            budget = st.select_slider(
                "Budget Range",
                options=["₹500–₹2K", "₹2K–₹5K", "₹5K–₹15K", "₹15K+"],
                value="₹2K–₹5K",
            )
            gender_ap = st.selectbox("Styling for", ["Women", "Men", "Unisex"], key="gender_ap")
            st.markdown("<br>", unsafe_allow_html=True)
            analyze_btn = st.button("✦ Generate Style Report", use_container_width=True)

    with col_result:
        if uploaded_image and analyze_btn:
            with st.spinner("Consulting Vision AI for your style profile..."):
                try:
                    focus_str = ",".join(focus) if focus else "Color Palette,Outfit Recommendations"
                    # BUG FIX: send focus/budget/gender as multipart form fields
                    # alongside the file so FastAPI Form() params receive them
                    files  = {"file": (uploaded_image.name, uploaded_image.getvalue(), uploaded_image.type)}
                    data   = {"focus": focus_str, "budget": budget, "gender": gender_ap}
                    resp   = requests.post(f"{API_BASE_URL}/analyze_photo", files=files, data=data, timeout=90)
                    if resp.status_code == 200:
                        result = resp.json()
                        if "analysis" in result:
                            st.markdown('<div class="rec-card">', unsafe_allow_html=True)
                            st.markdown(result["analysis"])
                            st.markdown('</div>', unsafe_allow_html=True)
                        else:
                            st.error(result.get("detail", "Failed to analyze image."))
                    else:
                        st.error(f"API Error {resp.status_code}: {resp.text}")
                except requests.exceptions.ConnectionError:
                    st.error("⚠️ Cannot connect to backend. Make sure FastAPI is running on port 8000.")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

        elif not uploaded_image:
            st.markdown("""
            <div class="card" style="text-align:center;padding:4rem 2rem;border:2px dashed #EDEAE2;">
                <div style="font-size:3rem;margin-bottom:1rem">📸</div>
                <p style="color:#6B7280;margin:0">Upload an image on the left to begin your style analysis</p>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: TRENDSENSE
# ══════════════════════════════════════════════════════════════════════════════
elif selected_page == "TrendSense":
    st.markdown("""
    <div class="page-header">
        <h1>TrendSense<span class="gold-dot"> ✦</span></h1>
        <p>Query global runway intelligence. Type any aesthetic, event, or season and get 3 hand-curated outfit blueprints with instant shopping links.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**Quick Searches:**")
    st.markdown("""
    <div style="margin-bottom:1.5rem">
        <span class="chip">🌸 Pastel Spring</span>
        <span class="chip">🖤 Dark Academia</span>
        <span class="chip">🌿 Quiet Luxury</span>
        <span class="chip">🎭 Maximalist Gala</span>
        <span class="chip">☀️ Beach Wedding Guest</span>
        <span class="chip">🏙️ Streetwear 2025</span>
        <span class="chip">🍂 Autumn Capsule</span>
        <span class="chip">✈️ Travel Chic</span>
    </div>
    """, unsafe_allow_html=True)

    col_q, col_filters = st.columns([2, 1], gap="large")
    with col_q:
        trend_query = st.text_input(
            "Describe your style vision",
            placeholder="E.g., Minimalist Office Autumn, Bohemian Festival, Coastal Grandmother...",
        )
    with col_filters:
        gender_ts = st.selectbox("Style For", ["Women", "Men", "Unisex"], key="gender_ts")
        season_ts = st.selectbox("Season", ["All Seasons", "Spring/Summer", "Autumn/Winter"], key="season_ts")
        budget_ts = st.selectbox("Budget", ["₹500–₹2K", "₹2K–₹5K", "₹5K–₹15K", "₹15K+"], key="budget_ts")

    col_b1, _ = st.columns([1, 3])
    with col_b1:
        discover_btn = st.button("✦ Discover Trends", use_container_width=True)

    if discover_btn:
        if trend_query:
            with st.spinner(f"Analyzing global trends for '{trend_query}'..."):
                try:
                    # BUG FIX: pass all filter fields — previously only query was sent
                    payload = {
                        "query":  trend_query,
                        "gender": gender_ts,
                        "season": season_ts,
                        "budget": budget_ts,
                    }
                    resp = requests.post(f"{API_BASE_URL}/trendsense", json=payload, timeout=90)
                    if resp.status_code == 200:
                        result = resp.json()
                        if "trends" in result:
                            st.markdown('<div class="rec-card">', unsafe_allow_html=True)
                            st.markdown(result["trends"])
                            st.markdown('</div>', unsafe_allow_html=True)
                        else:
                            st.error(result.get("detail", "Failed to fetch trends."))
                    else:
                        st.error(f"API Error {resp.status_code}: {resp.text}")
                except requests.exceptions.ConnectionError:
                    st.error("⚠️ Cannot connect to backend. Make sure FastAPI is running on port 8000.")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.warning("Please enter a style query.")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: OUTFIT TRY-ON
# ══════════════════════════════════════════════════════════════════════════════
elif selected_page == "Outfit Try-On":
    st.markdown("""
    <div class="page-header">
        <h1>Outfit Try-On<span class="gold-dot"> ✦</span></h1>
        <p>Upload your photo and a garment image. Our virtual fitting system composites them together so you can see the look before purchasing.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="stat-row"><div class="stat-pill">🤖 <span>IDM-VTON</span> compatible</div><div class="stat-pill">⚡ <span>Real-time</span> synthesis</div><div class="stat-pill">📐 <span>Silhouette</span> aware</div></div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1, 1], gap="large")
    with col1:
        st.markdown('<p style="font-weight:600;margin-bottom:0.5rem">① Your Photo</p>', unsafe_allow_html=True)
        person_image = st.file_uploader("Upload your photo", type=["jpg","png","jpeg"], key="vton_person", label_visibility="collapsed")
        if person_image:
            st.image(person_image, use_column_width=True)

    with col2:
        st.markdown('<p style="font-weight:600;margin-bottom:0.5rem">② Garment Photo</p>', unsafe_allow_html=True)
        outfit_image = st.file_uploader("Upload garment", type=["jpg","png","jpeg"], key="vton_outfit", label_visibility="collapsed")
        if outfit_image:
            st.image(outfit_image, use_column_width=True)

    with col3:
        st.markdown('<p style="font-weight:600;margin-bottom:0.5rem">③ Options</p>', unsafe_allow_html=True)
        garment_type = st.selectbox("Garment Type", ["Top / Shirt", "Full Outfit", "Dress", "Bottom / Trousers", "Jacket / Outerwear"])
        pose        = st.selectbox("Pose Mode", ["Natural", "Front-facing", "Three-quarter"])
        background  = st.selectbox("Background", ["Keep Original", "Studio White", "Outdoor", "Fashion Editorial"])

    st.markdown("<br>", unsafe_allow_html=True)
    tryon_btn = st.button("✦ Initiate Virtual Try-On", use_container_width=True)

    if tryon_btn:
        if person_image and outfit_image:
            # BUG FIX: actually call the /tryon endpoint instead of sleeping
            with st.spinner("Analysing garment and generating compatibility report..."):
                try:
                    files = {
                        "person_image": (person_image.name, person_image.getvalue(), person_image.type),
                        "outfit_image":  (outfit_image.name,  outfit_image.getvalue(),  outfit_image.type),
                    }
                    data = {
                        "garment_type": garment_type,
                        "pose":         pose,
                        "background":   background,
                    }
                    resp = requests.post(f"{API_BASE_URL}/tryon", files=files, data=data, timeout=120)
                    if resp.status_code == 200:
                        result = resp.json()
                        garment = result.get("garment_analysis", {})

                        # Garment info box
                        st.markdown(f"""
                        <div class="tryon-result">
                            <h3>✦ Garment Analysis</h3>
                            <p><strong>Detected:</strong> {garment.get('garment_name','—')}</p>
                            <p><strong>Color:</strong> {garment.get('color','—')} &nbsp;|&nbsp; <strong>Fabric:</strong> {garment.get('fabric_estimate','—')}</p>
                            <p><strong>Style Tags:</strong> {', '.join(garment.get('style_tags',[]))}</p>
                            <p><strong>Best For:</strong> {', '.join(garment.get('occasion_fit',[]))}</p>
                            <p><strong>Avoid With:</strong> {', '.join(garment.get('avoid_with',[]))}</p>
                        </div>
                        """, unsafe_allow_html=True)

                        # Compatibility report
                        compat = result.get("compatibility_report", "")
                        if compat:
                            st.markdown('<div class="rec-card" style="margin-top:1rem">', unsafe_allow_html=True)
                            st.markdown(compat)
                            st.markdown('</div>', unsafe_allow_html=True)
                    else:
                        st.error(f"API Error {resp.status_code}: {resp.text}")
                except requests.exceptions.ConnectionError:
                    st.error("⚠️ Cannot connect to backend. Make sure FastAPI is running on port 8000.")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.warning("Please upload both your photo and a garment photo to proceed.")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: STYLE DNA QUIZ
# ══════════════════════════════════════════════════════════════════════════════
elif selected_page == "Style DNA Quiz":
    st.markdown("""
    <div class="page-header">
        <h1>Style DNA Quiz<span class="gold-dot"> ✦</span></h1>
        <p>5 questions. Your personal style archetype, color palette, and a curated starter wardrobe — all AI-generated.</p>
    </div>
    """, unsafe_allow_html=True)

    if "quiz_step" not in st.session_state:
        st.session_state.quiz_step = 0
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}
    if "quiz_result" not in st.session_state:
        st.session_state.quiz_result = None

    questions = [
        {"q": "Your ideal Saturday looks like...",
         "options": ["Gallery + coffee + bookshop", "Hiking or outdoor sport", "Rooftop brunch with friends", "Home, Netflix, cozy everything"]},
        {"q": "Your wardrobe superpower would be...",
         "options": ["Always looks expensive", "Always looks effortless", "Always looks creative", "Always looks put-together"]},
        {"q": "Pick your signature color zone:",
         "options": ["Neutrals & earthy tones", "Monochrome black & white", "Bold brights & jewel tones", "Soft pastels & blush"]},
        {"q": "Your fashion icon is closest to:",
         "options": ["Audrey Hepburn (classic elegance)", "Rihanna (fearless maximalism)", "Zendaya (experimental chic)", "Kendall Jenner (quiet luxury)"]},
        {"q": "When getting dressed, you prioritize:",
         "options": ["Fit & silhouette above all", "Comfort first, always", "Making a statement", "Blending in with ease"]},
    ]

    step = st.session_state.quiz_step

    if step < len(questions):
        st.progress(step / len(questions), text=f"Question {step + 1} of {len(questions)}")
        st.markdown("<br>", unsafe_allow_html=True)
        q = questions[step]
        st.markdown(f'<p style="font-family:Cormorant Garamond,serif;font-size:1.6rem;font-weight:700;color:#060D1F">{q["q"]}</p>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        for i, opt in enumerate(q["options"]):
            if st.button(opt, key=f"q{step}_opt{i}", use_container_width=True):
                st.session_state.quiz_answers[step] = opt
                st.session_state.quiz_step += 1
                st.session_state.quiz_result = None   # reset previous result
                st.rerun()

    else:
        st.success("✦ Quiz complete! Generating your Style DNA...")

        # BUG FIX: actually call the API; only call once per completion
        if st.session_state.quiz_result is None:
            with st.spinner("Your AI stylist is crafting your profile..."):
                try:
                    # Keys must be strings for JSON; convert int keys → str
                    answers_payload = {str(k): v for k, v in st.session_state.quiz_answers.items()}
                    resp = requests.post(
                        f"{API_BASE_URL}/style_quiz",
                        json={"answers": answers_payload},
                        timeout=90,
                    )
                    if resp.status_code == 200:
                        st.session_state.quiz_result = resp.json().get("quiz_result", "")
                    else:
                        st.session_state.quiz_result = f"__error__:{resp.text}"
                except requests.exceptions.ConnectionError:
                    st.session_state.quiz_result = "__error__:Cannot connect to backend."
                except Exception as e:
                    st.session_state.quiz_result = f"__error__:{str(e)}"

        result = st.session_state.quiz_result
        if result and result.startswith("__error__:"):
            st.error(result.replace("__error__:", ""))
        elif result:
            st.markdown('<div class="rec-card">', unsafe_allow_html=True)
            st.markdown(result)
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("↺ Retake Quiz"):
            st.session_state.quiz_step    = 0
            st.session_state.quiz_answers = {}
            st.session_state.quiz_result  = None
            st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: MY WARDROBE
# ══════════════════════════════════════════════════════════════════════════════
elif selected_page == "My Wardrobe":
    st.markdown("""
    <div class="page-header">
        <h1>My Wardrobe<span class="gold-dot"> ✦</span></h1>
        <p>Catalog your existing pieces. Let AI build complete outfits from what you already own, and flag gaps in your wardrobe.</p>
    </div>
    """, unsafe_allow_html=True)

    # Session-state wardrobe list persists across reruns
    if "wardrobe_items" not in st.session_state:
        st.session_state.wardrobe_items = []
    if "wardrobe_report" not in st.session_state:
        st.session_state.wardrobe_report = None

    col_add, col_view = st.columns([1, 2], gap="large")

    with col_add:
        st.markdown('<div class="section-title" style="font-size:1.1rem">Add Item</div>', unsafe_allow_html=True)
        item_name    = st.text_input("Item Name", placeholder="E.g., Black tailored blazer")
        item_cat     = st.selectbox("Category", ["Tops", "Bottoms", "Dresses", "Outerwear", "Shoes", "Accessories", "Bags"])
        item_color   = st.text_input("Color", placeholder="E.g., Ivory white")
        item_season  = st.multiselect("Season", ["Spring", "Summer", "Autumn", "Winter"])
        item_occasion= st.multiselect("Occasion", ["Casual", "Work", "Evening", "Sport", "Travel"])

        if st.button("+ Add to Wardrobe", use_container_width=True):
            if item_name:
                st.session_state.wardrobe_items.append({
                    "name":     item_name,
                    "category": item_cat,
                    "color":    item_color,
                    "season":   item_season,
                    "occasion": item_occasion,
                })
                st.session_state.wardrobe_report = None   # reset report when wardrobe changes
                st.success(f"✦ '{item_name}' added!")
            else:
                st.warning("Enter an item name first.")

        if st.session_state.wardrobe_items:
            if st.button("🗑 Clear Wardrobe", use_container_width=True):
                st.session_state.wardrobe_items  = []
                st.session_state.wardrobe_report = None
                st.rerun()

    with col_view:
        st.markdown('<div class="section-title" style="font-size:1.1rem">Your Wardrobe</div>', unsafe_allow_html=True)

        display_items = st.session_state.wardrobe_items if st.session_state.wardrobe_items else [
            {"name": "White Silk Shirt",    "category": "Tops",      "icon": "👔"},
            {"name": "Navy Straight Jeans", "category": "Bottoms",   "icon": "👖"},
            {"name": "Tan Leather Loafers", "category": "Shoes",     "icon": "🥿"},
            {"name": "Camel Trench Coat",   "category": "Outerwear", "icon": "🧥"},
            {"name": "Black Wrap Dress",    "category": "Dresses",   "icon": "👗"},
            {"name": "Structured Tote",     "category": "Bags",      "icon": "👜"},
            {"name": "Gold Hoops",          "category": "Accessories","icon": "💍"},
            {"name": "White Sneakers",      "category": "Shoes",     "icon": "🥾"},
        ]

        cat_icons = {"Tops":"👔","Bottoms":"👖","Dresses":"👗","Outerwear":"🧥","Shoes":"👟","Accessories":"💍","Bags":"👜"}
        st.markdown('<div class="wardrobe-grid">', unsafe_allow_html=True)
        for item in display_items:
            icon = item.get("icon", cat_icons.get(item.get("category",""),"👕"))
            st.markdown(f"""
            <div class="wardrobe-item">
                <div class="item-icon">{icon}</div>
                <div class="item-name">{item.get('name','')}</div>
                <div class="item-tag">{item.get('category','')}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # BUG FIX: actually call /wardrobe_outfits
        if st.button("✦ Build Outfits From My Wardrobe", use_container_width=True):
            items_to_send = (
                st.session_state.wardrobe_items if st.session_state.wardrobe_items
                else [{"name": i.get("name",""), "category": i.get("category",""), "color": "", "season": [], "occasion": []}
                      for i in display_items]
            )
            with st.spinner("AI is curating outfits from your wardrobe..."):
                try:
                    resp = requests.post(
                        f"{API_BASE_URL}/wardrobe_outfits",
                        json={"items": items_to_send},
                        timeout=90,
                    )
                    if resp.status_code == 200:
                        st.session_state.wardrobe_report = resp.json().get("wardrobe_report", "")
                    else:
                        st.session_state.wardrobe_report = f"__error__:{resp.text}"
                except requests.exceptions.ConnectionError:
                    st.session_state.wardrobe_report = "__error__:Cannot connect to backend."
                except Exception as e:
                    st.session_state.wardrobe_report = f"__error__:{str(e)}"

        report = st.session_state.wardrobe_report
        if report:
            if report.startswith("__error__:"):
                st.error(report.replace("__error__:", ""))
            else:
                st.markdown('<div class="rec-card">', unsafe_allow_html=True)
                st.markdown(report)
                st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: AI STYLIST CHAT
# ══════════════════════════════════════════════════════════════════════════════
elif selected_page == "AI Stylist Chat":
    st.markdown("""
    <div class="page-header">
        <h1>AI Stylist Chat<span class="gold-dot"> ✦</span></h1>
        <p>Your personal AI stylist — available 24/7. Ask anything from outfit ideas to seasonal shopping strategy.</p>
    </div>
    """, unsafe_allow_html=True)

    # Initialise history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant", "content": "Hello ✦ I'm your personal AI stylist. Ask me anything — from what to wear to a gallery opening to how to transition your wardrobe into autumn. I'm here to help."}
        ]

    # BUG FIX: chat loop is properly indented inside this elif block
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            with st.chat_message("user", avatar="🙂"):
                st.markdown(msg["content"])
        else:
            with st.chat_message("assistant", avatar="👗"):
                st.markdown(msg["content"])

    st.markdown("""
    <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-bottom:1rem">
        <span class="chip">What to wear to a rooftop dinner?</span>
        <span class="chip">Build me a capsule wardrobe for travel</span>
        <span class="chip">How to style wide-leg trousers?</span>
        <span class="chip">Best fabrics for hot weather</span>
    </div>
    """, unsafe_allow_html=True)

    user_input = st.chat_input("Ask your stylist anything...")

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        with st.spinner("Your stylist is thinking..."):
            try:
                # BUG FIX: send history as plain list of dicts — matches backend Any type
                resp = requests.post(
                    f"{API_BASE_URL}/chat",
                    json={
                        "message": user_input,
                        "history": st.session_state.chat_history[:-1],  # exclude the msg just appended
                    },
                    timeout=60,
                )
                if resp.status_code == 200:
                    reply = resp.json().get("reply", "I couldn't process that. Please try again.")
                else:
                    reply = f"Backend error {resp.status_code}: {resp.text}"
            except requests.exceptions.ConnectionError:
                reply = "⚠️ Cannot connect to the backend. Make sure FastAPI is running on port 8000."
            except Exception as e:
                reply = f"Error: {str(e)}"

        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        st.rerun()