
import streamlit as st
from datetime import datetime

# =========================================================
# RASD | Premium Financial Intelligence Platform
# Arctic Glass Edition
# =========================================================

st.set_page_config(
    page_title="RASD | Market Intelligence",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------- DESIGN -------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --ink: #172b3a;
    --muted: #718493;
    --blue: #54b9d9;
    --blue-dark: #218eae;
    --ice: #eaf7fb;
    --line: #dceaf0;
    --white: #ffffff;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 8% 4%, rgba(125,215,235,.20), transparent 28%),
        linear-gradient(135deg, #f8fcfe 0%, #edf6fa 48%, #f9fcfd 100%);
    color: var(--ink);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff 0%, #f0f8fb 100%);
    border-right: 1px solid #dceaf0;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

.brand {
    font-size: 34px;
    font-weight: 800;
    letter-spacing: 5px;
    color: #18394b;
    margin-bottom: 0;
}

.brand-line {
    width: 52px;
    height: 4px;
    border-radius: 10px;
    background: linear-gradient(90deg, #4cb9d8, #a7e5f1);
    margin: 10px 0 25px 0;
}

.eyebrow {
    color: #2499b8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 9px;
}

.hero {
    background: linear-gradient(120deg, rgba(255,255,255,.97), rgba(235,248,252,.93));
    border: 1px solid rgba(194,224,234,.9);
    border-radius: 25px;
    padding: 30px 32px;
    box-shadow: 0 12px 35px rgba(41,104,130,.07);
    margin-bottom: 24px;
}

.hero h1 {
    font-size: clamp(28px, 4vw, 42px);
    color: #17364a;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin: 0 0 10px 0;
}

.hero p {
    color: #6b8290;
    font-size: 14px;
    margin: 0;
    line-height: 1.8;
}

.glass-card {
    background: rgba(255,255,255,.82);
    border: 1px solid #dcebf1;
    border-radius: 19px;
    padding: 21px;
    box-shadow: 0 7px 22px rgba(40,93,115,.045);
    min-height: 145px;
    margin-bottom: 14px;
}

.glass-card h3 {
    color: #18394b;
    font-size: 17px;
    margin: 7px 0 8px 0;
    font-weight: 750;
}

.glass-card p {
    color: #718593;
    font-size: 12px;
    line-height: 1.7;
    margin: 0;
}

.card-icon {
    color: #279cbb;
    font-size: 21px;
}

.section-title {
    color: #19394b;
    font-size: 23px;
    font-weight: 800;
    margin: 25px 0 5px 0;
}

.section-subtitle {
    color: #8194a0;
    font-size: 13px;
    margin-bottom: 18px;
}

.status-pill {
    display: inline-block;
    background: #fff6e7;
    border: 1px solid #f1dfb9;
    color: #9a7029;
    padding: 6px 11px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: .5px;
}

.info-box {
    background: #f1f9fc;
    border: 1px solid #d6eaf1;
    border-radius: 14px;
    padding: 14px 16px;
    color: #567181;
    font-size: 12px;
    line-height: 1.8;
    margin: 12px 0;
}

.market-card {
    background: linear-gradient(145deg, #ffffff, #eff9fc);
    border: 1px solid #d7eaf0;
    border-radius: 22px;
    padding: 24px;
    box-shadow: 0 9px 25px rgba(41,104,130,.06);
    min-height: 220px;
}

.market-label {
    color: #269bb9;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
}

.market-card h2 {
    color: #17384b;
    font-size: 25px;
    font-weight: 800;
    margin: 10px 0;
}

.market-card p {
    color: #738995;
    font-size: 12px;
    line-height: 1.8;
}

.metric-box {
    background: white;
    border: 1px solid #dcebf1;
    border-radius: 15px;
    padding: 16px;
    margin-bottom: 12px;
}

.metric-label {
    color: #7a909c;
    font-size: 11px;
    font-weight: 600;
}

.metric-value {
    color: #1c4054;
    font-size: 22px;
    font-weight: 800;
    margin-top: 6px;
}

hr {
    border-color: #dfebf0 !important;
}

.stButton > button {
    background: linear-gradient(100deg, #42afd0, #70cce0);
    color: white;
    border: 0;
    border-radius: 11px;
    padding: 10px 18px;
    font-weight: 700;
    transition: .2s;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #218eae, #54b9d9);
    color: white;
    border: 0;
    box-shadow: 0 5px 15px rgba(57,164,196,.2);
}

.stTextInput input, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
    border-radius: 10px !important;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #dfedf2;
    padding: 15px;
    border-radius: 14px;
}

footer {visibility: hidden;}
#MainMenu {visibility: hidden;}

@media (max-width: 700px) {
    .block-container {padding: 1rem;}
    .hero {padding: 22px;}
    .hero h1 {font-size: 27px;}
    .brand {font-size: 29px;}
}
</style>
""", unsafe_allow_html=True)

# ------------------------- SIDEBAR -------------------------

with st.sidebar:
    st.markdown('<div class="brand">RASD</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-line"></div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="eyebrow">MARKET INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    pages = [
        "Overview",
        "US Market",
        "Options Scanner",
        "Saudi Market",
        "Stock Analysis",
        "Risk Management",
        "About RASD"
    ]

    page = st.radio(
        "NAVIGATION",
        pages,
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown(
        '<span class="status-pill">DATA FEED NOT CONNECTED</span>',
        unsafe_allow_html=True
    )
    st.caption("Live market data will appear after connecting a data provider.")
    st.markdown("---")
    st.caption("RASD © 2026")
    st.caption("Monitor the market. Discover the opportunity.")

# ------------------------- HELPERS -------------------------

def hero(kicker, title, description):
    st.markdown(f"""
    <div class="hero">
        <div class="eyebrow">{kicker}</div>
        <h1>{title}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def card(icon, title, description):
    st.markdown(f"""
    <div class="glass-card">
        <div class="card-icon">{icon}</div>
        <h3>{title}</h3>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def market_status():
    st.markdown("""
    <div class="info-box">
        <b>Market data status: Not connected</b><br>
        This workspace is ready for live market data integration.
        No live prices, market movements, or trading signals are being displayed yet.
    </div>
    """, unsafe_allow_html=True)


def metric_card(label, value, note=""):
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div style="color:#91a3ad;font-size:10px;margin-top:5px;">{note}</div>
    </div>
    """, unsafe_allow_html=True)


# ------------------------- OVERVIEW -------------------------

if page == "Overview":

    hero(
        "YOUR MARKET INTELLIGENCE WORKSPACE",
        "See the market with clarity.",
        "A unified workspace for market monitoring, stock analysis and options research."
    )

    st.markdown(
        '<div class="section-title">Choose your market</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-subtitle">Each market has its own dedicated workspace and data.</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="market-card">
            <div class="market-label">GLOBAL MARKETS</div>
            <h2>US MARKET</h2>
            <p>
                Explore US equities, market indices and listed options.
                A dedicated workspace for NASDAQ and NYSE research.
            </p>
            <span class="status-pill">AWAITING LIVE DATA</span>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open US Market →", use_container_width=True):
            st.session_state["requested_page"] = "US Market"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="market-card">
            <div class="market-label">SAUDI EXCHANGE</div>
            <h2>SAUDI MARKET</h2>
            <p>
                Monitor Tadawul-listed stocks, market sectors and
                Saudi market opportunities in a separate workspace.
            </p>
            <span class="status-pill">AWAITING LIVE DATA</span>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Saudi Market →", use_container_width=True):
            st.session_state["requested_page"] = "Saudi Market"
            st.rerun()

    st.markdown(
        '<div class="section-title">Platform tools</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)
    with a:
        card("⌕", "Options Scanner", "A dedicated workspace for searching and filtering US options contracts.")
    with b:
        card("◈", "Stock Analysis", "Review a selected stock using your chosen analysis inputs.")
    with c:
        card("◇", "Risk Management", "Calculate position size, risk amount and potential risk-to-reward.")

    st.markdown("---")
    st.markdown("**Platform data status**")
    market_status()


# ------------------------- US MARKET -------------------------

elif page == "US Market":

    hero(
        "UNITED STATES",
        "US Market",
        "A dedicated workspace for US equities, indices and market research."
    )

    st.markdown('<span class="status-pill">LIVE DATA NOT CONNECTED</span>', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Market overview</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-subtitle">US market instruments are kept separate from the Saudi market.</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(3)
    with cols[0]:
        metric_card("NASDAQ Composite", "—", "Awaiting data provider")
    with cols[1]:
        metric_card("S&P 500", "—", "Awaiting data provider")
    with cols[2]:
        metric_card("NYSE", "—", "Awaiting data provider")

    market_status()

    st.markdown(
        '<div class="section-title">US market tools</div>',
        unsafe_allow_html=True
    )

    x, y = st.columns(2)
    with x:
        card("▥", "US Stocks", "Dedicated analysis area for US-listed stocks.")
    with y:
        card("⌁", "US Options", "Open the options scanner to prepare contract filters.")

    st.markdown("### US stock lookup")
    symbol = st.text_input("Enter US ticker symbol", placeholder="Example: AAPL, NVDA, TSLA")

    if st.button("Prepare stock analysis"):
        if symbol.strip():
            st.session_state["analysis_symbol"] = symbol.strip().upper()
            st.session_state["analysis_market"] = "US"
            st.info(
                f"{symbol.strip().upper()} selected. "
                "Connect a market-data provider to load its real analysis."
            )
        else:
            st.warning("Enter a ticker symbol first.")


# ------------------------- OPTIONS SCANNER -------------------------

elif page == "Options Scanner":

    hero(
        "US DERIVATIVES",
        "Options Scanner",
        "Build and organize your options search criteria in one dedicated workspace."
    )

    st.markdown('<span class="status-pill">SCANNER DATA NOT CONNECTED</span>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        This scanner currently collects your search criteria only.
        It does not retrieve live contracts, option chains, Greeks or trading signals.
        A compatible options-data provider is required to activate scanning.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Contract filters")

    c1, c2 = st.columns(2)

    with c1:
        ticker = st.text_input("Underlying ticker", placeholder="Example: NVDA")
        option_type = st.selectbox("Contract type", ["Call", "Put"])
        min_price = st.number_input("Minimum premium ($)", min_value=0.0, value=0.10, step=0.05)

    with c2:
        expiration = st.date_input("Expiration date")
        max_price = st.number_input("Maximum premium ($)", min_value=0.0, value=5.00, step=0.25)
        risk_level = st.selectbox("Preferred risk profile", ["Conservative", "Moderate", "Aggressive"])

    if st.button("Save scanner criteria", use_container_width=True):
        if max_price < min_price:
            st.error("Maximum premium must be greater than or equal to minimum premium.")
        else:
            st.session_state["scanner_filters"] = {
                "ticker": ticker.upper().strip(),
                "type": option_type,
                "expiration": str(expiration),
                "min_price": min_price,
                "max_price": max_price,
                "risk": risk_level
            }
            st.success("Search criteria saved in this session.")

    if "scanner_filters" in st.session_state:
        st.markdown("### Your saved search")
        st.json(st.session_state["scanner_filters"])

    st.markdown("---")
    st.markdown("### Scanner activation")
    st.caption(
        "To display real contracts, this section must be connected to an options-chain "
        "provider. No sample contracts or invented premiums are shown."
    )


# ------------------------- SAUDI MARKET -------------------------

elif page == "Saudi Market":

    hero(
        "SAUDI EXCHANGE",
        "Saudi Market",
        "A dedicated workspace for Tadawul-listed stocks and market sectors."
    )

    st.markdown('<span class="status-pill">LIVE DATA NOT CONNECTED</span>', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Saudi market overview</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(3)
    with cols[0]:
        metric_card("TASI", "—", "Awaiting data provider")
    with cols[1]:
        metric_card("Market breadth", "—", "Awaiting data provider")
    with cols[2]:
        metric_card("Trading volume", "—", "Awaiting data provider")

    market_status()

    st.markdown("### Saudi stock lookup")
    symbol = st.text_input("Enter Saudi stock symbol or code", placeholder="Example: 2222")

    if st.button("Prepare Saudi stock analysis"):
        if symbol.strip():
            st.session_state["analysis_symbol"] = symbol.strip().upper()
            st.session_state["analysis_market"] = "Saudi"
            st.info(
                f"{symbol.strip().upper()} selected. "
                "Connect a Saudi market-data provider to load real analysis."
            )
        else:
            st.warning("Enter a stock symbol or code first.")

    st.markdown("### Market sections")
    a, b, c = st.columns(3)
    with a:
        card("◈", "Listed Stocks", "Explore Saudi-listed companies.")
    with b:
        card("▥", "Market Sectors", "Organize stocks by their market sectors.")
    with c:
        card("⌁", "Stock Watchlist", "Prepare a watchlist for selected symbols.")


# ------------------------- STOCK ANALYSIS -------------------------

elif page == "Stock Analysis":

    hero(
        "RESEARCH WORKSPACE",
        "Stock Analysis",
        "Select a stock and organize the inputs required for a structured review."
    )

    st.markdown("""
    <div class="info-box">
        No automated technical or fundamental analysis is active yet.
        The calculations below are based only on values entered by you.
    </div>
    """, unsafe_allow_html=True)

    market = st.selectbox("Select market", ["US Market", "Saudi Market"])

    default_symbol = st.session_state.get("analysis_symbol", "")
    symbol = st.text_input("Stock symbol", value=default_symbol)

    st.markdown("### Price levels")
    a, b, c = st.columns(3)

    with a:
        entry = st.number_input("Entry price", min_value=0.0, value=0.0, step=0.01)
    with b:
        target = st.number_input("Target price", min_value=0.0, value=0.0, step=0.01)
    with c:
        stop = st.number_input("Stop-loss price", min_value=0.0, value=0.0, step=0.01)

    if st.button("Calculate price levels", use_container_width=True):
        if not symbol.strip():
            st.warning("Enter the stock symbol.")
        elif entry <= 0 or target <= 0 or stop <= 0:
            st.warning("Enter valid entry, target and stop-loss prices.")
        elif target == entry or stop == entry:
            st.warning("Entry, target and stop-loss must be different.")
        else:
            upside = ((target - entry) / entry) * 100
            downside = ((entry - stop) / entry) * 100

            st.markdown("### Calculation results")
            r1, r2 = st.columns(2)
            r1.metric("Potential price change to target", f"{upside:.2f}%")
            r2.metric("Price change to stop-loss", f"{-downside:.2f}%")

            if downside > 0:
                ratio = abs(target - entry) / abs(entry - stop)
                st.metric("Potential reward / risk ratio", f"1 : {ratio:.2f}")
            else:
                st.warning("Check the stop-loss level: it should be below entry for a long position.")

            st.caption("These are arithmetic calculations, not a market forecast or recommendation.")


# ------------------------- RISK MANAGEMENT -------------------------

elif page == "Risk Management":

    hero(
        "CAPITAL PROTECTION",
        "Risk Management",
        "Understand your potential exposure before considering a trade."
    )

    st.markdown("### Position risk calculator")

    a, b = st.columns(2)

    with a:
        capital = st.number_input(
            "Account capital",
            min_value=0.0,
            value=10000.0,
            step=500.0
        )
        risk_percent = st.number_input(
            "Risk per trade (%)",
            min_value=0.1,
            max_value=100.0,
            value=1.0,
            step=0.1
        )

    with b:
        entry = st.number_input(
            "Entry price",
            min_value=0.0,
            value=10.0,
            step=0.1
        )
        stop = st.number_input(
            "Stop-loss price",
            min_value=0.0,
            value=9.5,
            step=0.1
        )

    if st.button("Calculate risk", use_container_width=True):
        if capital <= 0 or entry <= 0 or stop <= 0:
            st.error("Please enter valid positive values.")
        elif entry == stop:
            st.error("Entry and stop-loss cannot be equal.")
        elif stop > entry:
            st.error("For this long-position calculator, stop-loss must be below entry.")
        else:
            risk_amount = capital * (risk_percent / 100)
            risk_per_share = entry - stop
            quantity = int(risk_amount / risk_per_share)
            position_value = quantity * entry

            st.markdown("### Risk summary")
            x, y, z = st.columns(3)

            with x:
                st.metric("Maximum planned risk", f"{risk_amount:,.2f}")
            with y:
                st.metric("Estimated quantity", f"{quantity:,}")
            with z:
                st.metric("Position value", f"{position_value:,.2f}")

            st.caption(
                "Illustrative calculation only. It excludes commissions, slippage, "
                "gaps, taxes and contract multipliers."
            )

    st.markdown("---")
    st.markdown("### Risk principles")
        with c1:
        card("01", "Define risk", "Know the amount you may lose before entering.")

    with c2:
        card("02", "Plan position size", "Position size should reflect your risk limit.")

    with c3:
        card("03", "Review exposure", "Avoid concentrating too much capital in one position.")
