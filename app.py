
import streamlit as st

# =====================================================
# RASD | ARCTIC GLASS
# Market Intelligence Platform
# =====================================================

st.set_page_config(
    page_title="RASD | Market Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

if "nav_page" not in st.session_state:
    st.session_state.nav_page = "Overview"

if "selected_symbol" not in st.session_state:
    st.session_state.selected_symbol = ""

if "selected_market" not in st.session_state:
    st.session_state.selected_market = "US"

if "scanner_filters" not in st.session_state:
    st.session_state.scanner_filters = None


# ---------------- DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 5%, rgba(130,220,240,.16), transparent 30%),
        linear-gradient(135deg, #f9fcfd, #edf7fa, #f9fcfd);
    color: #19394b;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff, #eff8fb);
    border-right: 1px solid #dcebf1;
}

.brand {
    color: #18394b;
    font-size: 35px;
    font-weight: 800;
    letter-spacing: 5px;
}

.brand-sub {
    color: #91a8b4;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 2px;
}

.brand-line {
    height: 4px;
    width: 48px;
    border-radius: 10px;
    margin: 13px 0 25px;
    background: linear-gradient(90deg, #4cb9d8, #b1e9f3);
}

.eyebrow {
    color: #269bb9;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.hero {
    background: linear-gradient(120deg, #ffffff, #ebf8fc);
    border: 1px solid #d8eaf0;
    border-radius: 24px;
    padding: 30px;
    box-shadow: 0 12px 35px rgba(41,104,130,.06);
    margin-bottom: 24px;
}

.hero h1 {
    color: #17384b;
    font-size: clamp(27px, 4vw, 42px);
    font-weight: 800;
    letter-spacing: -1.5px;
    margin: 0 0 10px;
}

.hero p {
    color: #718895;
    font-size: 13px;
    line-height: 1.8;
    margin: 0;
}

.section-title {
    color: #19394b;
    font-size: 22px;
    font-weight: 800;
    margin: 25px 0 5px;
}

.section-subtitle {
    color: #8195a0;
    font-size: 12px;
    margin-bottom: 18px;
}

.glass-card {
    background: rgba(255,255,255,.88);
    border: 1px solid #dcebf1;
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 7px 22px rgba(40,93,115,.045);
    min-height: 140px;
    margin-bottom: 13px;
}

.glass-card h3 {
    color: #19394b;
    font-size: 16px;
    margin: 8px 0;
    font-weight: 750;
}

.glass-card p {
    color: #748b99;
    font-size: 12px;
    line-height: 1.8;
    margin: 0;
}

.card-icon {
    color: #299dbb;
    font-size: 21px;
}

.market-card {
    background: linear-gradient(145deg, #ffffff, #eff9fc);
    border: 1px solid #d7eaf0;
    border-radius: 22px;
    padding: 25px;
    min-height: 220px;
    box-shadow: 0 9px 25px rgba(41,104,130,.05);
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
    margin: 12px 0;
}

.market-card p {
    color: #738995;
    font-size: 12px;
    line-height: 1.8;
}

.status-pill {
    display: inline-block;
    background: #fff7e9;
    border: 1px solid #f0e0bd;
    color: #98732e;
    padding: 6px 11px;
    border-radius: 20px;
    font-size: 9px;
    font-weight: 800;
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

.stButton > button {
    background: linear-gradient(100deg, #42afd0, #70cce0);
    color: white;
    border: 0;
    border-radius: 11px;
    padding: 10px 16px;
    font-weight: 700;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #218eae, #54b9d9);
    color: white;
    border: 0;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #dfedf2;
    padding: 14px;
    border-radius: 14px;
}

hr {
    border-color: #dfebf0 !important;
}

footer, #MainMenu {
    visibility: hidden;
}

@media (max-width: 700px) {
    .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 21px;
    }

    .hero h1 {
        font-size: 27px;
    }

    .brand {
        font-size: 29px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- FUNCTIONS ----------------

def show_hero(kicker, title, description):
    st.markdown(
        f"""
        <div class="hero">
            <div class="eyebrow">{kicker}</div>
            <h1>{title}</h1>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_card(icon, title, description):
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="card-icon">{icon}</div>
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_metric(label, value, note):
    st.markdown(
        f"""
        <div class="metric-box">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div style="color:#91a3ad;font-size:10px;margin-top:5px;">
                {note}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_data_notice(market_name):
    st.info(
        f"{market_name} data is not connected yet. "
        "Live prices and market signals will appear after connecting "
        "a verified data provider."
    )


def go_to(page_name):
    st.session_state.nav_page = page_name
    st.rerun()


# ---------------- SIDEBAR ----------------

pages = [
    "Overview",
    "US Market",
    "Options Scanner",
    "Saudi Market",
    "Stock Analysis",
    "Risk Management",
    "About RASD"
]

with st.sidebar:

    st.markdown(
        """
        <div class="brand">RASD</div>
        <div class="brand-sub">MARKET INTELLIGENCE</div>
        <div class="brand-line"></div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="eyebrow">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    if st.session_state.nav_page not in pages:
        st.session_state.nav_page = "Overview"

    selected_page = st.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state.nav_page),
        label_visibility="collapsed"
    )

    st.session_state.nav_page = selected_page

    st.markdown("---")

    st.markdown(
        '<span class="status-pill">DATA FEED NOT CONNECTED</span>',
        unsafe_allow_html=True
    )

    st.caption("Live data integration is pending.")
    st.markdown("---")
    st.caption("RASD © 2026")
    st.caption("Monitor the market. Discover the opportunity.")

page = st.session_state.nav_page


# =====================================================
# OVERVIEW
# =====================================================

if page == "Overview":

    show_hero(
        "YOUR MARKET INTELLIGENCE WORKSPACE",
        "See the market with clarity.",
        "A unified workspace for market monitoring, stock analysis and options research."
    )

    st.markdown(
        '<div class="section-title">Choose your market</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Independent workspaces. Clear market separation.</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:

        st.markdown(
            """
            <div class="market-card">
                <div class="market-label">GLOBAL MARKETS</div>
                <h2>US MARKET</h2>
                <p>
                    Research US-listed equities, major indices and
                    listed options in a dedicated workspace.
                </p>
                <span class="status-pill">AWAITING LIVE DATA</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("Explore US Market →", use_container_width=True):
            go_to("US Market")

    with right:

        st.markdown(
            """
            <div class="market-card">
                <div class="market-label">SAUDI EXCHANGE</div>
                <h2>SAUDI MARKET</h2>
                <p>
                    Research Tadawul-listed stocks, market indices
                    and sectors in a separate workspace.
                </p>
                <span class="status-pill">AWAITING LIVE DATA</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("Explore Saudi Market →", use_container_width=True):
            go_to("Saudi Market")

    st.markdown(
        '<div class="section-title">Research tools</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    with a:
        show_card("⌕", "Options Scanner", "Organize your search criteria for US options contracts.")

    with b:
        show_card("◈", "Stock Analysis", "Review selected stocks and calculate important price levels.")

    with c:
        show_card("◇", "Risk Management", "Calculate position size and planned trade exposure.")

    st.markdown("---")
    st.markdown("**Platform data transparency**")
    show_data_notice("Market")


# =====================================================
# US MARKET
# =====================================================

elif page == "US Market":

    show_hero(
        "UNITED STATES",
        "US Market",
        "A dedicated research workspace for US equities and indices."
    )

    st.markdown(
        '<span class="status-pill">LIVE DATA NOT CONNECTED</span>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Market overview</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    with a:
        show_metric("NASDAQ COMPOSITE", "—", "Awaiting data provider")

    with b:
        show_metric("S&P 500", "—", "Awaiting data provider")

    with c:
        show_metric("NYSE", "—", "Awaiting data provider")

    show_data_notice("US Market")

    st.markdown("### US stock lookup")

    symbol = st.text_input(
        "US ticker symbol",
        placeholder="Example: AAPL, NVDA, TSLA"
    )

    if st.button("Prepare US stock analysis", use_container_width=True):

        if symbol.strip():
            st.session_state.selected_symbol = symbol.strip().upper()
            st.session_state.selected_market = "US"
            go_to("Stock Analysis")
        else:
            st.warning("Please enter a ticker symbol.")


# =====================================================
# OPTIONS SCANNER
# =====================================================

elif page == "Options Scanner":

    show_hero(
        "US DERIVATIVES",
        "Options Scanner",
        "A dedicated workspace for organizing your US options search."
    )

    st.markdown(
        '<span class="status-pill">SCANNER DATA NOT CONNECTED</span>',
        unsafe_allow_html=True
    )

    st.info(
        "The scanner currently collects search criteria only. "
        "It does not retrieve live contracts, option chains, Greeks "
        "or trading signals. A compatible options-data provider "
        "is required to activate scanning."
    )

    st.markdown("### Contract filters")

    left, right = st.columns(2)

    with left:

        ticker = st.text_input(
            "Underlying ticker",
            placeholder="Example: NVDA"
        )

        option_type = st.selectbox(
            "Contract type",
            ["Call", "Put"]
        )

        min_price = st.number_input(
            "Minimum premium ($)",
            min_value=0.0,
            value=0.10,
            step=0.05
        )

    with right:

        expiration = st.date_input("Expiration date")

        max_price = st.number_input(
            "Maximum premium ($)",
            min_value=0.0,
            value=5.00,
            step=0.25
        )

        risk_level = st.selectbox(
            "Preferred risk profile",
            ["Conservative", "Moderate", "Aggressive"]
        )

    if st.button("Save scanner criteria", use_container_width=True):

        if max_price < min_price:

            st.error(
                "Maximum premium must be greater than or equal to minimum premium."
            )

        else:

            st.session_state.scanner_filters = {
                "Ticker": ticker.strip().upper(),
                "Type": option_type,
                "Expiration": str(expiration),
                "Minimum premium": min_price,
                "Maximum premium": max_price,
                "Risk profile": risk_level
            }

            st.success("Search criteria saved for this session.")

    if st.session_state.scanner_filters is not None:

        st.markdown("### Saved search criteria")
        st.json(st.session_state.scanner_filters)

    st.markdown("---")
    st.markdown("### Scanner activation")

    st.caption(
        "Real contract results require an options-chain data provider. "
        "No invented contracts or premiums are displayed."
    )


# =====================================================
# SAUDI MARKET
# =====================================================

elif page == "Saudi Market":

    show_hero(
        "SAUDI EXCHANGE",
        "Saudi Market",
        "A dedicated research workspace for Tadawul-listed stocks and sectors."
    )

    st.markdown(
        '<span class="status-pill">LIVE DATA NOT CONNECTED</span>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Saudi market overview</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    with a:
        show_metric("TASI", "—", "Awaiting data provider")

    with b:
        show_metric("MARKET BREADTH", "—", "Awaiting data provider")

    with c:
        show_metric("TRADING VOLUME", "—", "Awaiting data provider")

    show_data_notice("Saudi Market")

    st.markdown("### Saudi stock lookup")

    symbol = st.text_input(
        "Saudi stock symbol or code",
        placeholder="Example: 2222"
    )

    if st.button("Prepare Saudi stock analysis", use_container_width=True):

        if symbol.strip():
            st.session_state.selected_symbol = symbol.strip().upper()
            st.session_state.selected_market = "Saudi"
            go_to("Stock Analysis")
        else:
            st.warning("Please enter a stock symbol or code.")


# =====================================================
# STOCK ANALYSIS
# =====================================================

elif page == "Stock Analysis":

    show_hero(
        "RESEARCH WORKSPACE",
        "Stock Analysis",
        "Organize your stock review and calculate important price levels."
    )

    st.info(
        "Automated technical analysis, fundamental data and AI signals "
        "are not connected yet. Calculations below use only the values "
        "you enter."
    )

    default_market = st.session_state.selected_market

    market_options = ["US Market", "Saudi Market"]

    market_index = 0 if default_market == "US" else 1

    market = st.selectbox(
        "Select market",
        market_options,
        index=market_index
    )

    symbol = st.text_input(
        "Stock symbol",
        value=st.session_state.selected_symbol
    )

    st.markdown("### Price levels")

    a, b, c = st.columns(3)

    with a:
        entry = st.number_input(
            "Entry price",
            min_value=0.0,
            value=0.0,
            step=0.01
        )

    with b:
        target = st.number_input(
            "Target price",
            min_value=0.0,
            value=0.0,
            step=0.01
        )

    with c:
        stop = st.number_input(
            "Stop-loss price",
            min_value=0.0,
            value=0.0,
            step=0.01
        )

    if st.button("Calculate price levels", use_container_width=True):

        if not symbol.strip():

            st.warning("Please enter the stock symbol.")

        elif entry <= 0 or target <= 0 or stop <= 0:

            st.warning("Please enter valid positive prices.")

        elif target == entry or stop == entry:

            st.warning("Entry, target and stop-loss must be different.")

        else:

            upside = ((target - entry) / entry) * 100
            downside = ((entry - stop) / entry) * 100

            st.markdown("### Calculation results")

            x, y = st.columns(2)

            with x:
                st.metric(
                    "Price change to target",
                    f"{upside:+.2f}%"
                )

            with y:
                st.metric(
                    "Price change to stop-loss",
                    f"{-downside:+.2f}%"
                )

            if downside > 0:

                ratio = abs(target - entry) / abs(entry - stop)

                st.metric(
                    "Potential reward / risk ratio",
                    f"1 : {ratio:.2f}"
                )

            else:

                st.warning(
                    "For a long position, stop-loss should be below entry."
                )

            st.caption(
                "Arithmetic calculation only. This is not a market forecast "
                "or investment recommendation."
            )


# =====================================================
# RISK MANAGEMENT
# =====================================================

elif page == "Risk Management":

    show_hero(
        "CAPITAL PROTECTION",
        "Risk Management",
        "Understand your potential exposure before considering a trade."
    )

    st.markdown("### Position risk calculator")

    left, right = st.columns(2)

    with left:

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

    with right:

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

            st.error(
                "For this long-position calculator, stop-loss must be below entry."
            )

        else:

            risk_amount = capital * (risk_percent / 100)
            risk_per_share = entry - stop

            quantity = int(risk_amount / risk_per_share)
            position_value = quantity * entry

            st.markdown("### Risk summary")

            x, y, z = st.columns(3)

            with x:
                st.metric(
                    "Maximum planned risk",
                    f"{risk_amount:,.2f}"
                )

            
