"""
Beam Deflection Calculator — Streamlit
Cantilever Beam · Point Load at Free End
E fixed at 210 GPa (Steel)
"""

import streamlit as st
import time

st.set_page_config(
    page_title="Beam Deflection Calculator",
    page_icon="⚙",
    layout="centered",
)

# ── Session state init ────────────────────────────────────────────────────────
if "dark_mode"      not in st.session_state: st.session_state.dark_mode      = True
if "splash_done"    not in st.session_state: st.session_state.splash_done    = False
if "splash_started" not in st.session_state: st.session_state.splash_started = False

# ══════════════════════════════════════════════════════════════════════════════
#  SPLASH SCREEN  (JS countdown — no page freeze)
# ══════════════════════════════════════════════════════════════════════════════
if not st.session_state.splash_done:

    # Hide ALL streamlit chrome during splash
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&family=Barlow:wght@300;400;600&display=swap');

    html, body, [class*="css"], .stApp { background:#020810 !important; }
    #MainMenu, footer, header { visibility:hidden !important; }
    .block-container { padding:0 !important; max-width:100% !important; }

    /* ── splash wrapper ── */
    .splash {
        position: fixed; inset: 0;
        display: flex; flex-direction: column;
        align-items: center; justify-content: center;
        background: radial-gradient(ellipse at 50% 40%, #061828 0%, #020810 70%);
        z-index: 9999;
        animation: splashFadeOut 0.8s ease 5s forwards;
    }
    @keyframes splashFadeOut {
        to { opacity:0; pointer-events:none; }
    }

    /* animated grid lines */
    .splash::before {
        content:'';
        position:absolute; inset:0;
        background-image:
            linear-gradient(rgba(0,212,170,0.04) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0,212,170,0.04) 1px, transparent 1px);
        background-size: 50px 50px;
        animation: gridMove 8s linear infinite;
    }
    @keyframes gridMove {
        0%   { transform: translateY(0); }
        100% { transform: translateY(50px); }
    }

    /* glowing ring */
    .splash-ring {
        width: 160px; height: 160px;
        border-radius: 50%;
        border: 2px solid transparent;
        border-top-color: #00D4AA;
        border-right-color: #00D4AA44;
        animation: spin 1.4s linear infinite;
        position: relative;
        margin-bottom: 36px;
        box-shadow: 0 0 40px #00D4AA33;
    }
    .splash-ring::after {
        content:'';
        position:absolute; inset:12px;
        border-radius:50%;
        border: 1px solid transparent;
        border-bottom-color: #FF6B35;
        border-left-color: #FF6B3544;
        animation: spinR 2s linear infinite;
    }
    @keyframes spin  { to { transform: rotate(360deg);  } }
    @keyframes spinR { to { transform: rotate(-360deg); } }

    /* icon inside ring */
    .splash-icon {
        position:absolute; inset:0;
        display:flex; align-items:center; justify-content:center;
        font-size: 52px;
        animation: pulse 2s ease-in-out infinite;
    }
    @keyframes pulse {
        0%,100% { filter: drop-shadow(0 0 8px #00D4AA88); }
        50%      { filter: drop-shadow(0 0 24px #00D4AAcc); }
    }

    /* title */
    .splash-title {
        font-family: 'Orbitron', monospace;
        font-size: 32px; font-weight: 900;
        color: #00D4AA;
        letter-spacing: 4px;
        text-align: center;
        text-shadow: 0 0 30px #00D4AA66;
        animation: fadeUp 0.8s ease 0.3s both;
        margin-bottom: 6px;
    }
    .splash-sub {
        font-family: 'Share Tech Mono', monospace;
        font-size: 13px; color: #5B7FA6;
        letter-spacing: 3px; text-align:center;
        animation: fadeUp 0.8s ease 0.5s both;
        margin-bottom: 8px;
    }
    .splash-tag {
        font-family: 'Share Tech Mono', monospace;
        font-size: 11px; color: #FF6B3599;
        letter-spacing: 2px; text-align:center;
        animation: fadeUp 0.8s ease 0.7s both;
        margin-bottom: 48px;
    }
    @keyframes fadeUp {
        from { opacity:0; transform:translateY(16px); }
        to   { opacity:1; transform:translateY(0);    }
    }

    /* progress bar */
    .splash-bar-wrap {
        width: 320px; height: 3px;
        background: #0D1B2A;
        border-radius: 2px;
        overflow: hidden;
        margin-bottom: 16px;
        animation: fadeUp 0.6s ease 0.9s both;
    }
    .splash-bar {
        height: 100%; width: 0%;
        background: linear-gradient(90deg, #00D4AA, #FF6B35);
        border-radius: 2px;
        animation: fillBar 5s linear 0s forwards;
        box-shadow: 0 0 10px #00D4AA88;
    }
    @keyframes fillBar {
        from { width:0%;   }
        to   { width:100%; }
    }

    /* countdown */
    .splash-count {
        font-family: 'Orbitron', monospace;
        font-size: 13px; color: #2A4060;
        letter-spacing: 2px;
        animation: fadeUp 0.6s ease 1s both;
    }
    #countdown { color: #00D4AA88; }

    /* spec pills */
    .splash-pills {
        display:flex; gap:12px; margin-top:40px;
        animation: fadeUp 0.8s ease 1.2s both;
    }
    .splash-pill {
        background: #0D1B2A;
        border: 1px solid #1E3448;
        border-radius: 20px;
        padding: 6px 16px;
        font-family: 'Share Tech Mono', monospace;
        font-size: 11px; color: #5B7FA6;
    }
    .splash-pill span { color: #00D4AA; }
    </style>

    <div class="splash" id="splashEl">
      <div class="splash-ring">
        <div class="splash-icon">⚙</div>
      </div>
      <div class="splash-title">BEAM DEFLECTION</div>
      <div class="splash-sub">STRUCTURAL ANALYSIS CALCULATOR</div>
      <div class="splash-tag">CANTILEVER · POINT LOAD · STEEL</div>
      <div class="splash-bar-wrap"><div class="splash-bar"></div></div>
      <div class="splash-count">LOADING &nbsp; <span id="countdown">5</span></div>
      <div class="splash-pills">
        <div class="splash-pill">E = <span>210 GPa</span></div>
        <div class="splash-pill">Steel <span>✓</span></div>
        <div class="splash-pill">SI <span>Units</span></div>
      </div>
    </div>

    <script>
    (function() {
      var n = 5;
      var el = document.getElementById('countdown');
      var iv = setInterval(function() {
        n--;
        if (el) el.textContent = n;
        if (n <= 0) clearInterval(iv);
      }, 1000);
    })();
    </script>
    """, unsafe_allow_html=True)

    # Python-side 5-second wait, then flip flag and rerun
    time.sleep(5)
    st.session_state.splash_done = True
    st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN APP
# ══════════════════════════════════════════════════════════════════════════════

# ── Theme colours ─────────────────────────────────────────────────────────────
if st.session_state.dark_mode:
    BG          = "#080C10"
    CARD        = "#0D1B2A"
    CARD2       = "#071018"
    CARD3       = "#0A1520"
    BORDER      = "#1E3448"
    BORDER2     = "#243D54"
    TEXT        = "#DCE6F0"
    MUTED       = "#5B7FA6"
    ACCENT      = "#00D4AA"
    ACCENT2     = "#FF6B35"
    ACCENT3     = "#4D9FFF"
    INPUT_BG    = "#060E18"
    INPUT_TXT   = "#DCE6F0"
    LABEL_COL   = "#4A6880"
    HR_COL      = "#1E3448"
    BADGE_OK_BG = "#081A10"; BADGE_OK_BD = "#3FB950"; BADGE_OK_TX = "#3FB950"
    BADGE_WN_BG = "#1A1200"; BADGE_WN_BD = "#D29922"; BADGE_WN_TX = "#D29922"
    BADGE_ER_BG = "#180808"; BADGE_ER_BD = "#F85149"; BADGE_ER_TX = "#F85149"
    TOGGLE_ICON = "☀️  Light"
    FOOTER_COL  = "#152030"
    GLOW        = "0 0 20px #00D4AA22"
    GLOW2       = "0 0 30px #00D4AA44"
else:
    BG          = "#F0F4F8"
    CARD        = "#FFFFFF"
    CARD2       = "#F7FAFC"
    CARD3       = "#EDF2F7"
    BORDER      = "#CBD5E0"
    BORDER2     = "#A0AEC0"
    TEXT        = "#1A202C"
    MUTED       = "#718096"
    ACCENT      = "#00835F"
    ACCENT2     = "#C84B11"
    ACCENT3     = "#2B6CB0"
    INPUT_BG    = "#FFFFFF"
    INPUT_TXT   = "#1A202C"
    LABEL_COL   = "#4A5568"
    HR_COL      = "#CBD5E0"
    BADGE_OK_BG = "#F0FFF4"; BADGE_OK_BD = "#276749"; BADGE_OK_TX = "#22543D"
    BADGE_WN_BG = "#FFFBEB"; BADGE_WN_BD = "#975A16"; BADGE_WN_TX = "#7B341E"
    BADGE_ER_BG = "#FFF5F5"; BADGE_ER_BD = "#C53030"; BADGE_ER_TX = "#742A2A"
    TOGGLE_ICON = "🌙  Dark"
    FOOTER_COL  = "#CBD5E0"
    GLOW        = "0 2px 8px rgba(0,131,95,0.15)"
    GLOW2       = "0 4px 16px rgba(0,131,95,0.25)"

E_Pa = 210e9

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&family=Barlow:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"], .stApp {{
    font-family: 'Barlow', sans-serif !important;
    background-color: {BG} !important;
    color: {TEXT} !important;
}}
.block-container {{
    padding-top: 1.2rem !important;
    padding-bottom: 3rem !important;
    max-width: 860px !important;
    background-color: {BG} !important;
}}

/* ── HEADER ── */
.hdr {{
    background: linear-gradient(135deg, {CARD} 0%, {CARD3} 100%);
    border: 1px solid {BORDER};
    border-left: 5px solid {ACCENT};
    border-radius: 10px;
    padding: 24px 30px 18px 30px;
    margin-bottom: 20px;
    box-shadow: {GLOW};
    position: relative; overflow: hidden;
}}
.hdr::after {{
    content:'';
    position:absolute; top:-40px; right:-40px;
    width:160px; height:160px; border-radius:50%;
    background: radial-gradient({ACCENT}18, transparent 70%);
    pointer-events:none;
}}
.hdr-icon {{
    font-size: 28px; margin-bottom: 8px;
    display:block;
    animation: spinSlow 8s linear infinite;
}}
@keyframes spinSlow {{ to {{ transform: rotate(360deg); }} }}
.hdr-title {{
    font-family: 'Orbitron', monospace;
    font-size: 22px; font-weight: 900;
    color: {ACCENT};
    letter-spacing: 3px;
    margin: 0 0 5px 0;
    text-shadow: 0 0 20px {ACCENT}44;
}}
.hdr-sub {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    color: {MUTED};
    letter-spacing: 2px;
    margin: 0;
}}

/* ── CONSTANT BADGE ── */
.const-banner {{
    background: linear-gradient(90deg, {CARD2}, {CARD3});
    border: 1px solid {BORDER};
    border-left: 4px solid {ACCENT2};
    border-radius: 8px;
    padding: 12px 20px;
    display: flex; align-items: center; gap: 14px;
    margin-bottom: 22px;
    box-shadow: {GLOW};
}}
.const-dot {{
    width:10px; height:10px; border-radius:50%;
    background:{ACCENT2};
    box-shadow: 0 0 8px {ACCENT2}88;
    flex-shrink:0;
    animation: blink 2s ease-in-out infinite;
}}
@keyframes blink {{
    0%,100% {{ opacity:1; }}
    50%      {{ opacity:0.3; }}
}}
.const-text {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 13px; color: {ACCENT2};
    letter-spacing: 1px;
}}
.const-label {{
    font-family: 'Barlow', sans-serif;
    font-size: 11px; color: {MUTED};
    margin-left: auto;
}}

/* ── SECTION LABELS ── */
.slabel {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px; color: {ACCENT};
    letter-spacing: 4px;
    display: flex; align-items: center; gap: 10px;
    margin: 24px 0 14px 0;
}}
.slabel::after {{
    content:''; flex:1; height:1px;
    background: linear-gradient(90deg, {BORDER2}, transparent);
}}

/* ── INPUT CARDS ── */
.input-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 10px;
    padding: 18px 18px 14px 18px;
    box-shadow: {GLOW};
    transition: border-color 0.2s, box-shadow 0.2s;
}}
.input-card:hover {{
    border-color: {ACCENT}66;
    box-shadow: {GLOW2};
}}

/* ── I RESULT BOX ── */
.i-result {{
    background: {CARD2};
    border: 1px solid {BORDER};
    border-left: 3px solid {ACCENT};
    border-radius: 6px;
    padding: 10px 16px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px; color: {MUTED};
    margin-top: 8px;
}}
.i-result b {{ color: {ACCENT}; }}

/* ── RESULT MAIN CARD ── */
.res-main {{
    background: linear-gradient(135deg, {CARD} 0%, {CARD3} 100%);
    border: 1px solid {BORDER};
    border-top: 4px solid {ACCENT};
    border-radius: 12px;
    padding: 28px 24px 22px;
    text-align: center;
    margin-bottom: 14px;
    box-shadow: {GLOW2};
    position: relative; overflow: hidden;
}}
.res-main::before {{
    content:'';
    position:absolute; bottom:-30px; left:50%;
    transform: translateX(-50%);
    width:200px; height:60px; border-radius:50%;
    background: radial-gradient({ACCENT}18, transparent 70%);
    pointer-events:none;
}}
.res-main-lbl {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px; color: {MUTED};
    letter-spacing: 4px; margin-bottom: 12px;
}}
.res-main-val {{
    font-family: 'Orbitron', monospace;
    font-size: 42px; font-weight: 900;
    color: {ACCENT};
    line-height: 1;
    text-shadow: 0 0 30px {ACCENT}55;
    animation: countIn 0.4s ease both;
}}
@keyframes countIn {{
    from {{ opacity:0; transform:scale(0.92); }}
    to   {{ opacity:1; transform:scale(1);    }}
}}
.res-main-unit {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px; color: {MUTED};
    letter-spacing: 3px; margin-top: 8px;
}}

/* ── MINI RESULT CARDS ── */
.res-mini {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 10px;
    padding: 16px 12px;
    text-align: center;
    box-shadow: {GLOW};
    transition: transform 0.15s, box-shadow 0.15s;
}}
.res-mini:hover {{
    transform: translateY(-2px);
    box-shadow: {GLOW2};
}}
.res-mini-lbl {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 9px; color: {MUTED};
    letter-spacing: 2px; margin-bottom: 6px;
}}
.res-mini-val {{
    font-family: 'Orbitron', monospace;
    font-size: 18px; font-weight: 700;
    color: {TEXT};
}}

/* ── BADGES ── */
.badge-ok   {{ background:{BADGE_OK_BG}; border:1px solid {BADGE_OK_BD}; color:{BADGE_OK_TX}; border-radius:8px; padding:12px 20px; font-size:13px; font-family:'Share Tech Mono',monospace; margin-top:12px; display:flex; align-items:center; gap:10px; }}
.badge-warn {{ background:{BADGE_WN_BG}; border:1px solid {BADGE_WN_BD}; color:{BADGE_WN_TX}; border-radius:8px; padding:12px 20px; font-size:13px; font-family:'Share Tech Mono',monospace; margin-top:12px; display:flex; align-items:center; gap:10px; }}
.badge-err  {{ background:{BADGE_ER_BG}; border:1px solid {BADGE_ER_BD}; color:{BADGE_ER_TX}; border-radius:8px; padding:12px 20px; font-size:13px; font-family:'Share Tech Mono',monospace; margin-top:12px; display:flex; align-items:center; gap:10px; }}

/* ── SUMMARY STRIP ── */
.summary-strip {{
    background: {CARD2};
    border: 1px solid {BORDER};
    border-radius: 8px;
    padding: 14px 20px;
    display: flex; gap: 24px; flex-wrap: wrap;
    margin-top: 14px;
}}
.s-item {{ display:flex; flex-direction:column; gap:2px; }}
.s-key {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 9px; color: {MUTED}; letter-spacing: 2px;
}}
.s-val {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 13px; font-weight:600; color: {ACCENT2};
}}

/* ── INPUTS override ── */
div[data-testid="stNumberInput"] label,
div[data-testid="stSelectbox"]  label {{
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 11px !important; color: {LABEL_COL} !important;
    letter-spacing: 2px !important;
}}
div[data-testid="stNumberInput"] input {{
    background-color: {INPUT_BG} !important;
    color: {INPUT_TXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 6px !important;
    font-family: 'Orbitron', monospace !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}}
div[data-testid="stNumberInput"] input:focus {{
    border-color: {ACCENT} !important;
    box-shadow: 0 0 0 3px {ACCENT}22 !important;
}}
div[data-testid="stSelectbox"] > div > div {{
    background-color: {INPUT_BG} !important;
    color: {INPUT_TXT} !important;
    border: 1px solid {BORDER} !important;
    font-family: 'Share Tech Mono', monospace !important;
    border-radius: 6px !important;
}}

/* ── BUTTON ── */
div[data-testid="stButton"] > button {{
    background: {CARD2} !important;
    color: {MUTED} !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 11px !important;
    border: 1px solid {BORDER} !important;
    border-radius: 20px !important;
    padding: 5px 18px !important;
    transition: all 0.2s !important;
}}
div[data-testid="stButton"] > button:hover {{
    border-color: {ACCENT} !important;
    color: {ACCENT} !important;
    box-shadow: 0 0 10px {ACCENT}33 !important;
}}

hr {{ border-color: {HR_COL} !important; margin: 20px 0 !important; }}
#MainMenu, footer {{ visibility: hidden; }}
</style>
""", unsafe_allow_html=True)

# ── Header row ────────────────────────────────────────────────────────────────
h1, h2 = st.columns([6, 1])
with h2:
    if st.button(TOGGLE_ICON):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()
with h1:
    st.markdown(f"""
    <div class="hdr">
      <span class="hdr-icon">⚙</span>
      <p class="hdr-title">BEAM DEFLECTION CALCULATOR</p>
      <p class="hdr-sub">CANTILEVER BEAM &nbsp;·&nbsp; POINT LOAD AT FREE END &nbsp;·&nbsp; STRUCTURAL STEEL</p>
    </div>""", unsafe_allow_html=True)

# ── E constant banner ─────────────────────────────────────────────────────────
st.markdown(f"""
<div class="const-banner">
  <div class="const-dot"></div>
  <div class="const-text">E &nbsp;=&nbsp; 210.00 GPa &nbsp;·&nbsp; Young's Modulus</div>
  <div class="const-label">FIXED CONSTANT — STRUCTURAL STEEL</div>
</div>""", unsafe_allow_html=True)

# ── Inputs ────────────────────────────────────────────────────────────────────
st.markdown('<div class="slabel">VARIABLE INPUTS</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    P = st.number_input("LOAD  P  (N)", min_value=0.0, value=10.0,
                        step=1.0, format="%.4f",
                        help="Point load at the free end of the cantilever")
with col2:
    L_mm = st.number_input("LENGTH  L  (mm)", min_value=0.0, value=175.0,
                           step=1.0, format="%.2f",
                           help="Span length of beam in millimetres")

# ── Moment of Inertia ─────────────────────────────────────────────────────────
st.markdown('<div class="slabel">MOMENT OF INERTIA  I</div>', unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    I_mode = st.selectbox("Input Mode",
                          ["Calculate from b & h  (rectangle)",
                           "Enter I directly  (mm⁴)",
                           "Enter I directly  (m⁴)"])

if I_mode.startswith("Calculate"):
    cb, ch = st.columns(2)
    with cb:
        b_mm = st.number_input("Width  b  (mm)", min_value=0.001,
                               value=25.2, step=0.1, format="%.3f")
    with ch:
        h_mm = st.number_input("Height  h  (mm)", min_value=0.001,
                               value=4.2, step=0.1, format="%.3f")
    I_mm4 = (b_mm * h_mm**3) / 12.0
    I_m4  = I_mm4 * 1e-12
    st.markdown(f"""
    <div class="i-result">
      Computed &nbsp;<b>I = {I_mm4:.4f} mm⁴</b> &nbsp;=&nbsp; {I_m4:.4e} m⁴
    </div>""", unsafe_allow_html=True)

elif "mm⁴" in I_mode:
    I_mm4 = st.number_input("I  (mm⁴)", min_value=1e-6, value=155.5848,
                             step=0.1, format="%.4f",
                             help="Second moment of area in mm⁴")
    I_m4  = I_mm4 * 1e-12
else:
    I_m4 = st.number_input("I  (m⁴)", min_value=1e-20, value=1.555848e-10,
                            step=1e-13, format="%.6e",
                            help="Second moment of area in m⁴")
    I_mm4 = I_m4 * 1e12

# ── Live Results ──────────────────────────────────────────────────────────────
st.markdown('<div class="slabel">RESULTS</div>', unsafe_allow_html=True)

if P <= 0 or L_mm <= 0 or I_m4 <= 0:
    st.markdown(f"""
    <div class="res-main">
      <div class="res-main-lbl">DEFLECTION  δ</div>
      <div class="res-main-val" style="font-size:24px;color:{MUTED};text-shadow:none;">
        Enter valid inputs above
      </div>
    </div>""", unsafe_allow_html=True)
else:
    L_m      = L_mm / 1000.0
    delta_m  = (P * L_m**3) / (3.0 * E_Pa * I_m4)
    delta_mm = delta_m * 1000.0
    delta_um = delta_m * 1e6
    ratio    = L_m / delta_m

    # Main result
    st.markdown(f"""
    <div class="res-main">
      <div class="res-main-lbl">DEFLECTION  δ</div>
      <div class="res-main-val">{delta_m:.6e}</div>
      <div class="res-main-unit">M E T R E S</div>
    </div>""", unsafe_allow_html=True)

    # Mini cards
    rc1, rc2, rc3 = st.columns(3)
    with rc1:
        st.markdown(f"""
        <div class="res-mini">
          <div class="res-mini-lbl">δ  IN  mm</div>
          <div class="res-mini-val">{delta_mm:.5f}</div>
        </div>""", unsafe_allow_html=True)
    with rc2:
        st.markdown(f"""
        <div class="res-mini">
          <div class="res-mini-lbl">δ  IN  μm</div>
          <div class="res-mini-val">{delta_um:.3f}</div>
        </div>""", unsafe_allow_html=True)
    with rc3:
        st.markdown(f"""
        <div class="res-mini">
          <div class="res-mini-lbl">L / δ  RATIO</div>
          <div class="res-mini-val">{ratio:.1f}</div>
        </div>""", unsafe_allow_html=True)

    # Status badge
    if delta_mm < 0.1:
        st.markdown('<div class="badge-ok"><span>✔</span> NEGLIGIBLE — Structure well within safe limits</div>',
                    unsafe_allow_html=True)
    elif delta_mm < 2.0:
        st.markdown('<div class="badge-warn"><span>⚠</span> MODERATE — Verify against allowable deflection limits</div>',
                    unsafe_allow_html=True)
    else:
        st.markdown('<div class="badge-err"><span>✖</span> LARGE — Review design: increase I or reduce L / P</div>',
                    unsafe_allow_html=True)

    # Summary strip
    st.markdown(f"""
    <div class="summary-strip">
      <div class="s-item"><div class="s-key">LOAD  P</div><div class="s-val">{P} N</div></div>
      <div class="s-item"><div class="s-key">LENGTH  L</div><div class="s-val">{L_mm} mm</div></div>
      <div class="s-item"><div class="s-key">MODULUS  E</div><div class="s-val">210 GPa</div></div>
      <div class="s-item"><div class="s-key">INERTIA  I</div><div class="s-val">{I_mm4:.3f} mm⁴</div></div>
      <div class="s-item"><div class="s-key">DEFLECTION  δ</div><div class="s-val">{delta_m:.4e} m</div></div>
    </div>""", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(f"""
<div style="font-size:10px;color:{FOOTER_COL};font-family:'Share Tech Mono',monospace;
            text-align:center;letter-spacing:2px;">
  BEAM DEFLECTION CALCULATOR &nbsp;·&nbsp; CANTILEVER &nbsp;·&nbsp; E = 210 GPa FIXED
</div>""", unsafe_allow_html=True)