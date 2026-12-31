import streamlit as st
import requests
import re
from datetime import date
from typing import Optional, Dict, Any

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
DEFAULTS = {
    "nav_page": "Overview",
    "selected_symbol": "",
    "selected_market": "US",
    "scanner_filters": None,
    "language": "English",
}
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value

LANG = st.session_state.language == "العربية"
DIR = "rtl" if LANG else "ltr"

# ---------------- TRANSLATIONS ----------------
T = {
    "brand_sub": ("MARKET INTELLIGENCE", "ذكاء الأسواق"),
    "workspace": ("WORKSPACE", "مساحة العمل"),
    "overview": ("Overview", "الرئيسية"),
    "us": ("US Market", "السوق الأمريكي"),
    "options": ("Options Scanner", "ماسح الأوبشن"),
    "saudi": ("Saudi Market", "السوق السعودي"),
    "analysis": ("Stock Analysis", "تحليل الأسهم"),
    "risk": ("Risk Management", "إدارة المخاطر"),
    "about": ("About RASD", "عن RASD"),
    "feed_status": ("DATA FEED STATUS", "حالة اتصال البيانات"),
    "connected": ("CONNECTED", "متصل"),
    "not_connected": ("NOT CONNECTED", "غير متصل"),
    "language": ("Language / اللغة", "اللغة / Language"),
    "english": ("English", "English"),
    "arabic": ("العربية", "العربية"),
    "tagline": ("Monitor the market. Discover the opportunity.", "راقب السوق. اكتشف الفرصة."),
    "overview_kicker": ("YOUR MARKET INTELLIGENCE WORKSPACE", "مساحة ذكاء الأسواق الخاصة بك"),
    "overview_title": ("See the market with clarity.", "راقب الأسواق بوضوح."),
    "overview_desc": ("A unified workspace for market monitoring, stock analysis and options research.", "منصة موحدة لمتابعة الأسواق وتحليل الأسهم والبحث في عقود الأوبشن."),
    "choose_market": ("Choose your market", "اختر السوق"),
    "separate": ("Independent workspaces. Clear market separation.", "مساحات مستقلة وفصل واضح بين الأسواق."),
    "global": ("GLOBAL MARKETS", "الأسواق العالمية"),
    "us_desc": ("Research US-listed equities, major ETFs and listed options.", "تابع الأسهم الأمريكية وصناديق المؤشرات وعقود الأوبشن."),
    "saudi_exchange": ("SAUDI EXCHANGE", "السوق السعودي"),
    "saudi_desc": ("Research Tadawul-listed stocks and market overview.", "تابع الأسهم المدرجة في تداول ومؤشرات السوق."),
    "explore_us": ("Explore US Market →", "استكشف السوق الأمريكي ←"),
    "explore_saudi": ("Explore Saudi Market →", "استكشف السوق السعودي ←"),
    "research_tools": ("Research tools", "أدوات البحث"),
    "options_desc": ("Search available US options snapshots and Greeks.", "ابحث في بيانات عقود الأوبشن الأمريكية ومؤشراتها."),
    "analysis_desc": ("Review a stock quote and calculate price levels.", "راجع سعر السهم واحسب مستويات الأسعار."),
    "risk_desc": ("Calculate position size and planned trade exposure.", "احسب حجم الصفقة والمخاطرة المتوقعة."),
    "transparency": ("Platform data transparency", "شفافية بيانات المنصة"),
    "us_kicker": ("UNITED STATES", "الولايات المتحدة"),
    "us_title": ("US Market", "السوق الأمريكي"),
    "us_desc2": ("A dedicated research workspace for US equities and market proxies.", "مساحة مستقلة لمتابعة الأسهم الأمريكية وصناديق المؤشرات."),
    "market_overview": ("Market overview", "نظرة عامة على السوق"),
    "proxy_note": ("ETF proxies — not official index values.", "صناديق مؤشرات بديلة — وليست القيم الرسمية للمؤشرات."),
    "ticker_lookup": ("US stock lookup", "البحث عن سهم أمريكي"),
    "ticker": ("Ticker symbol", "رمز السهم"),
    "prepare_analysis": ("Prepare stock analysis", "الانتقال لتحليل السهم"),
    "enter_ticker": ("Please enter a ticker symbol.", "من فضلك أدخل رمز السهم."),
    "options_kicker": ("US DERIVATIVES", "مشتقات السوق الأمريكي"),
    "options_title": ("Options Scanner", "ماسح الأوبشن"),
    "options_desc2": ("Search available option snapshots for a US underlying symbol.", "ابحث عن بيانات عقود الأوبشن المتاحة للسهم الأمريكي."),
    "underlying": ("Underlying ticker", "رمز السهم الأساسي"),
    "contract_type": ("Contract type", "نوع العقد"),
    "call": ("Call", "كول"),
    "put": ("Put", "بوت"),
    "min_premium": ("Minimum premium ($)", "أقل سعر للعقد بالدولار"),
    "max_premium": ("Maximum premium ($)", "أعلى سعر للعقد بالدولار"),
    "expiration": ("Expiration date", "تاريخ الانتهاء"),
    "risk_profile": ("Preferred risk profile", "مستوى المخاطرة المفضل"),
    "conservative": ("Conservative", "متحفظ"),
    "moderate": ("Moderate", "متوسط"),
    "aggressive": ("Aggressive", "مرتفع"),
    "scan": ("Scan contracts", "ابحث عن العقود"),
    "saudi_kicker": ("SAUDI EXCHANGE", "السوق السعودي"),
    "saudi_title": ("Saudi Market", "السوق السعودي"),
    "saudi_desc2": ("A dedicated workspace for Tadawul-listed stocks.", "مساحة مستقلة للأسهم المدرجة في تداول."),
    "saudi_lookup": ("Saudi stock lookup", "البحث عن سهم سعودي"),
    "saudi_symbol": ("Saudi stock code", "رمز السهم السعودي"),
    "prepare_saudi": ("Prepare Saudi stock analysis", "الانتقال لتحليل السهم السعودي"),
    "stock_kicker": ("RESEARCH WORKSPACE", "مساحة التحليل"),
    "stock_title": ("Stock Analysis", "تحليل الأسهم"),
    "stock_desc": ("Review a verified quote and calculate long or short price levels.", "راجع السعر المتاح واحسب مستويات صفقة شراء أو بيع."),
    "market": ("Select market", "اختر السوق"),
    "entry": ("Entry price", "سعر الدخول"),
    "target": ("Target price", "السعر المستهدف"),
    "stop": ("Stop-loss price", "سعر وقف الخسارة"),
    "direction": ("Position direction", "اتجاه الصفقة"),
    "long": ("Long", "شراء"),
    "short": ("Short", "بيع"),
    "calculate": ("Calculate price levels", "احسب مستويات الأسعار"),
    "risk_kicker": ("CAPITAL PROTECTION", "حماية رأس المال"),
    "risk_title": ("Risk Management", "إدارة المخاطر"),
    "risk_desc": ("Understand your potential exposure before considering a trade.", "افهم حجم المخاطرة قبل التفكير في الصفقة."),
    "capital": ("Account capital", "رأس المال"),
    "risk_pct": ("Risk per trade (%)", "نسبة المخاطرة في الصفقة (%)"),
    "calculate_risk": ("Calculate risk", "احسب المخاطرة"),
    "about_kicker": ("ABOUT THE PLATFORM", "عن المنصة"),
    "about_title": ("About RASD", "عن RASD"),
    "about_desc": ("Market research and risk-awareness workspace.", "مساحة لمتابعة الأسواق والبحث وإدارة المخاطر."),
    "save_filters": ("Save search criteria", "حفظ معايير البحث"),
    "saved": ("Saved search criteria", "معايير البحث المحفوظة"),
    "source": ("Data source", "مصدر البيانات"),
    "updated": ("Last update", "آخر تحديث"),
    "delayed": ("Delayed data", "بيانات متأخرة"),
    "live": ("Real-time", "بيانات مباشرة"),
    "no_data": ("No verified data returned. Check API credentials, symbol and provider access.", "لم تصل بيانات موثوقة. راجع مفاتيح API ورمز السهم وصلاحية المزود."),
    "missing_keys": ("API keys are not configured. Add them in Streamlit Secrets to activate market data.", "مفاتيح API غير مضافة. أضفها في Streamlit Secrets لتفعيل بيانات السوق."),
    "api_error": ("Data provider request failed", "فشل الاتصال بمزود البيانات"),
    "not_advice": ("Research tool only. Not investment advice and does not execute trades.", "أداة بحث فقط، وليست توصية استثمارية ولا تنفذ صفقات."),
    "fetch_quote": ("Fetch verified quote", "جلب السعر الموثوق"),
    "price_levels": ("Price levels", "مستويات الأسعار"),
    "max_premium_error": ("Maximum premium must be greater than or equal to minimum premium.", "يجب أن يكون الحد الأقصى لسعر العقد أكبر من أو يساوي الحد الأدنى."),
    "contracts_found": ("contracts returned by Alpaca.", "عقدًا تم العثور عليها من Alpaca."),
    "no_contracts": ("No contracts matched the selected filters. Try a later expiry or wider premium range.", "لا توجد عقود مطابقة للفلاتر. جرّب تاريخ انتهاء أبعد أو نطاق سعر أوسع."),
    "long_rule": ("For a long setup, Stop < Entry < Target.", "في صفقة الشراء يجب أن يكون وقف الخسارة أقل من الدخول، والهدف أعلى منه."),
    "short_rule": ("For a short setup, Target < Entry < Stop.", "في صفقة البيع يجب أن يكون الهدف أقل من الدخول، ووقف الخسارة أعلى منه."),
    "positive_prices": ("Enter positive prices.", "أدخل أسعارًا أكبر من صفر."),
    "risk_rule": ("Check values: long stop must be below entry; short stop must be above entry.", "راجع القيم: وقف خسارة الشراء أقل من الدخول، ووقف خسارة البيع أعلى من الدخول."),
    "quantity": ("Quantity", "الكمية"),
    "position_value": ("Position value", "قيمة المركز"),
    "capital_warning": ("Required position value exceeds account capital. Consider reducing quantity.", "قيمة المركز المطلوبة تتجاوز رأس المال. فكّر في تقليل الكمية."),
    "risk_excludes": ("Excludes fees, slippage, gaps and currency conversion.", "الحساب لا يشمل العمولات والانزلاق السعري والفجوات وتحويل العملات."),
    "max_planned_risk": ("Maximum planned risk", "أقصى مخاطرة مخططة"),
    "about_sep_title": ("Market separation", "فصل الأسواق"),
    "about_sep_desc": ("US, Saudi and options workspaces are kept distinct.", "مساحات السوق الأمريكي والسعودي والأوبشن منفصلة عن بعضها."),
    "about_data_title": ("Verified data", "بيانات موثوقة"),
    "about_data_desc": ("Prices are displayed with their source and timestamp where available.", "تُعرض الأسعار مع مصدرها ووقت تحديثها متى توفرت البيانات."),
    "about_risk_title": ("Risk awareness", "إدارة المخاطر"),
    "about_risk_desc": ("Tools help calculate exposure; they do not execute trades.", "الأدوات تساعد على حساب المخاطرة ولا تنفذ أي صفقات."),
}

def tr(key):
    value = T.get(key, (key, key))
    return value[1] if LANG else value[0]

# ---------------- DESIGN ----------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Cairo:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {{ font-family: {'Cairo' if LANG else 'Inter'}, sans-serif; }}
.stApp {{
 background: radial-gradient(circle at 10% 5%, rgba(130,220,240,.16), transparent 30%),
 linear-gradient(135deg,#f9fcfd,#edf7fa,#f9fcfd); color:#19394b;
}}
.block-container {{ max-width:1450px; padding-top:2rem; padding-bottom:3rem; }}
[data-testid="stSidebar"] {{ background:linear-gradient(180deg,#fff,#eff8fb); border-right:1px solid #dcebf1; }}
.brand {{ color:#18394b; font-size:35px; font-weight:800; letter-spacing:5px; }}
.brand-sub {{ color:#91a8b4; font-size:9px; font-weight:700; letter-spacing:2px; }}
.brand-line {{ height:4px; width:48px; border-radius:10px; margin:13px 0 25px; background:linear-gradient(90deg,#4cb9d8,#b1e9f3); }}
.eyebrow {{ color:#269bb9; font-size:10px; font-weight:800; letter-spacing:2px; margin-bottom:10px; }}
.hero {{ background:linear-gradient(120deg,#fff,#ebf8fc); border:1px solid #d8eaf0; border-radius:24px; padding:30px; box-shadow:0 12px 35px rgba(41,104,130,.06); margin-bottom:24px; }}
.hero h1 {{ color:#17384b; font-size:clamp(27px,4vw,42px); font-weight:800; letter-spacing:-1px; margin:0 0 10px; }}
.hero p {{ color:#718895; font-size:13px; line-height:1.8; margin:0; }}
.section-title {{ color:#19394b; font-size:22px; font-weight:800; margin:25px 0 5px; }}
.section-subtitle {{ color:#8195a0; font-size:12px; margin-bottom:18px; }}
.glass-card {{ background:rgba(255,255,255,.88); border:1px solid #dcebf1; border-radius:18px; padding:20px; box-shadow:0 7px 22px rgba(40,93,115,.045); min-height:140px; margin-bottom:13px; }}
.glass-card h3 {{ color:#19394b; font-size:16px; margin:8px 0; font-weight:750; }}
.glass-card p {{ color:#748b99; font-size:12px; line-height:1.8; margin:0; }}
.card-icon {{ color:#299dbb; font-size:21px; }}
.market-card {{ background:linear-gradient(145deg,#fff,#eff9fc); border:1px solid #d7eaf0; border-radius:22px; padding:25px; min-height:220px; box-shadow:0 9px 25px rgba(41,104,130,.05); }}
.market-label {{ color:#269bb9; font-size:10px; font-weight:800; letter-spacing:2px; }}
.market-card h2 {{ color:#17384b; font-size:25px; font-weight:800; margin:12px 0; }}
.market-card p {{ color:#738995; font-size:12px; line-height:1.8; }}
.status-pill {{ display:inline-block; background:#fff7e9; border:1px solid #f0e0bd; color:#98732e; padding:6px 11px; border-radius:20px; font-size:9px; font-weight:800; }}
.info-box {{ background:#f1f9fc; border:1px solid #d6eaf1; border-radius:14px; padding:14px 16px; color:#567181; font-size:12px; line-height:1.8; margin:12px 0; }}
.metric-box {{ background:white; border:1px solid #dcebf1; border-radius:15px; padding:16px; margin-bottom:12px; }}
.metric-label {{ color:#7a909c; font-size:11px; font-weight:600; }}
.metric-value {{ color:#1c4054; font-size:22px; font-weight:800; margin-top:6px; }}
.stButton>button {{ background:linear-gradient(100deg,#42afd0,#70cce0); color:white; border:0; border-radius:11px; padding:10px 16px; font-weight:700; }}
.stButton>button:hover {{ background:linear-gradient(100deg,#218eae,#54b9d9); color:white; border:0; }}
[data-testid="stMetric"] {{ background:white; border:1px solid #dfedf2; padding:14px; border-radius:14px; }}
hr {{ border-color:#dfebf0 !important; }} footer,#MainMenu {{ visibility:hidden; }}
@media(max-width:700px) {{ .block-container{{padding:1rem}} .hero{{padding:21px}} .hero h1{{font-size:27px}} .brand{{font-size:29px}} }}
</style>
<div dir="{DIR}"></div>
""", unsafe_allow_html=True)

# ---------------- PROVIDER HELPERS ----------------
def get_secret(section, key, default=""):
    try:
        return st.secrets.get(section, {}).get(key, default)
    except Exception:
        return default

ALPACA_KEY = get_secret("alpaca", "api_key")
ALPACA_SECRET = get_secret("alpaca", "api_secret")
SAHMK_KEY = get_secret("sahmk", "api_key")

def api_get(url, headers=None, params=None, timeout=15):
    response = requests.get(url, headers=headers or {}, params=params or {}, timeout=timeout)
    response.raise_for_status()
    return response.json()

@st.cache_data(ttl=60, show_spinner=False)
def alpaca_latest_trade(symbol):
    if not ALPACA_KEY or not ALPACA_SECRET:
        return None, "missing_keys"
    headers = {"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET}
    try:
        data = api_get(f"https://data.alpaca.markets/v2/stocks/{symbol}/trades/latest",
                       headers=headers, params={"feed": "iex"})
        return data.get("trade"), None
    except Exception as exc:
        return None, str(exc)

@st.cache_data(ttl=60, show_spinner=False)
def alpaca_option_snapshots(symbol):
    if not ALPACA_KEY or not ALPACA_SECRET:
        return None, "missing_keys"
    headers = {"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET}
    try:
        data = api_get(f"https://data.alpaca.markets/v1beta1/options/snapshots/{symbol}",
                       headers=headers, params={"feed": "indicative", "limit": 1000})
        return data.get("snapshots", {}), None
    except Exception as exc:
        return None, str(exc)

@st.cache_data(ttl=300, show_spinner=False)
def sahmk_quote(symbol):
    if not SAHMK_KEY:
        return None, "missing_keys"
    try:
        data = api_get(f"https://api.sahmk.sa/api/v1/quote/{symbol}/",
                       headers={"X-API-Key": SAHMK_KEY})
        return data, None
    except Exception as exc:
        return None, str(exc)

@st.cache_data(ttl=300, show_spinner=False)
def sahmk_market_summary():
    if not SAHMK_KEY:
        return None, "missing_keys"
    try:
        data = api_get("https://api.sahmk.sa/api/v1/market/summary/",
                       headers={"X-API-Key": SAHMK_KEY})
        return data, None
    except Exception as exc:
        return None, str(exc)

def show_hero(kicker, title, description):
    st.markdown(f'<div class="hero" dir="{DIR}"><div class="eyebrow">{kicker}</div><h1>{title}</h1><p>{description}</p></div>', unsafe_allow_html=True)

def show_card(icon, title, description):
    st.markdown(f'<div class="glass-card" dir="{DIR}"><div class="card-icon">{icon}</div><h3>{title}</h3><p>{description}</p></div>', unsafe_allow_html=True)

def show_metric(label, value, note=""):
    st.markdown(f'<div class="metric-box" dir="{DIR}"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div style="color:#91a3ad;font-size:10px;margin-top:5px;">{note}</div></div>', unsafe_allow_html=True)

def show_provider_error(error):
    if error == "missing_keys":
        st.warning(tr("missing_keys"))
    elif error:
        st.error(f"{tr('api_error')}: {error}")
    else:
        st.info(tr("no_data"))

def go_to(page_name):
    st.session_state.nav_page = page_name
    st.rerun()

# ---------------- SIDEBAR ----------------
PAGES = ["Overview", "US Market", "Options Scanner", "Saudi Market", "Stock Analysis", "Risk Management", "About RASD"]
PAGE_KEYS = ["overview", "us", "options", "saudi", "analysis", "risk", "about"]
PAGE_LABELS = [tr(k) for k in PAGE_KEYS]
LABEL_TO_PAGE = dict(zip(PAGE_LABELS, PAGES))

with st.sidebar:
    st.markdown('<div class="brand">RASD</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="brand-sub">{tr("brand_sub")}</div><div class="brand-line"></div>', unsafe_allow_html=True)
    language_choice = st.selectbox(tr("language"), ["English", "العربية"],
                                   index=0 if not LANG else 1, key="language_selector")
    desired_language = "العربية" if language_choice == "العربية" else "English"
    if desired_language != st.session_state.language:
        st.session_state.language = desired_language
        st.rerun()
    st.markdown(f'<div class="eyebrow">{tr("workspace")}</div>', unsafe_allow_html=True)
    if st.session_state.nav_page not in PAGES:
        st.session_state.nav_page = "Overview"
    selected_label = st.radio("Navigation", PAGE_LABELS,
                              index=PAGES.index(st.session_state.nav_page),
                              label_visibility="collapsed")
    st.session_state.nav_page = LABEL_TO_PAGE[selected_label]
    st.markdown("---")
    st.caption(tr("feed_status"))
    us_ok = bool(ALPACA_KEY and ALPACA_SECRET)
    sa_ok = bool(SAHMK_KEY)
    st.caption(f"US / Options: {tr('connected') if us_ok else tr('not_connected')}")
    st.caption(f"Saudi: {tr('connected') if sa_ok else tr('not_connected')}")
    st.markdown("---")
    st.caption("RASD © 2026")
    st.caption(tr("tagline"))

page = st.session_state.nav_page

# =====================================================
# OVERVIEW
# =====================================================
if page == "Overview":
    show_hero(tr("overview_kicker"), tr("overview_title"), tr("overview_desc"))
    st.markdown(f'<div class="section-title">{tr("choose_market")}</div><div class="section-subtitle">{tr("separate")}</div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        st.markdown(f'<div class="market-card" dir="{DIR}"><div class="market-label">{tr("global")}</div><h2>{tr("us")}</h2><p>{tr("us_desc")}</p><span class="status-pill">{tr("connected") if us_ok else tr("not_connected")}</span></div>', unsafe_allow_html=True)
        if st.button(tr("explore_us"), use_container_width=True): go_to("US Market")
    with right:
        st.markdown(f'<div class="market-card" dir="{DIR}"><div class="market-label">{tr("saudi_exchange")}</div><h2>{tr("saudi")}</h2><p>{tr("saudi_desc")}</p><span class="status-pill">{tr("connected") if sa_ok else tr("not_connected")}</span></div>', unsafe_allow_html=True)
        if st.button(tr("explore_saudi"), use_container_width=True): go_to("Saudi Market")
    st.markdown(f'<div class="section-title">{tr("research_tools")}</div>', unsafe_allow_html=True)
    a,b,c = st.columns(3)
    with a: show_card("⌕", tr("options"), tr("options_desc"))
    with b: show_card("◈", tr("analysis"), tr("analysis_desc"))
    with c: show_card("◇", tr("risk"), tr("risk_desc"))
    st.markdown("---")
    st.markdown(f"**{tr('transparency')}**")
    st.caption(tr("not_advice"))
