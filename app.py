import streamlit as st
import requests
import re
from datetime import date

st.set_page_config(page_title="RASD | Market Intelligence", page_icon="📊", layout="wide", initial_sidebar_state="expanded")

# ---------------- SESSION ----------------
DEFAULTS = {"nav_page": "Overview", "selected_symbol": "", "selected_market": "US",
            "scanner_filters": None, "language": "English"}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

LANG = st.session_state.language == "العربية"
DIR = "rtl" if LANG else "ltr"

# ---------------- TRANSLATIONS ----------------
T = {
"brand_sub":("MARKET INTELLIGENCE","ذكاء الأسواق"), "workspace":("WORKSPACE","مساحة العمل"),
"overview":("Overview","الرئيسية"), "us":("US Market","السوق الأمريكي"),
"options":("Options Scanner","ماسح الأوبشن"), "saudi":("Saudi Market","السوق السعودي"),
"analysis":("Stock Analysis","تحليل الأسهم"), "risk":("Risk Management","إدارة المخاطر"),
"about":("About RASD","عن RASD"), "language":("Language / اللغة","اللغة / Language"),
"feed":("DATA FEED STATUS","حالة اتصال البيانات"), "configured":("KEYS CONFIGURED","المفاتيح مضافة"),
"not_configured":("NOT CONFIGURED","غير مضاف"),
"tagline":("Monitor the market. Discover the opportunity.","راقب السوق. اكتشف الفرصة."),
"overview_kicker":("YOUR MARKET INTELLIGENCE WORKSPACE","مساحة ذكاء الأسواق الخاصة بك"),
"overview_title":("See the market with clarity.","راقب الأسواق بوضوح."),
"overview_desc":("A unified workspace for market monitoring, stock analysis and options research.","منصة موحدة لمتابعة الأسواق وتحليل الأسهم والبحث في الأوبشن."),
"choose":("Choose your market","اختر السوق"), "separate":("Independent workspaces. Clear market separation.","مساحات مستقلة وفصل واضح بين الأسواق."),
"global":("GLOBAL MARKETS","الأسواق العالمية"), "saudi_exchange":("SAUDI EXCHANGE","السوق السعودي"),
"us_desc":("Research US-listed equities, major ETFs and listed options.","تابع الأسهم الأمريكية وصناديق المؤشرات وعقود الأوبشن."),
"saudi_desc":("Research Tadawul-listed stocks and market overview.","تابع الأسهم المدرجة في تداول ومؤشرات السوق."),
"explore_us":("Explore US Market →","استكشف السوق الأمريكي ←"),
"explore_saudi":("Explore Saudi Market →","استكشف السوق السعودي ←"),
"tools":("Research tools","أدوات البحث"), "options_desc":("Search available US options snapshots and Greeks.","ابحث في بيانات عقود الأوبشن الأمريكية ومؤشراتها."),
"analysis_desc":("Review a stock quote and calculate price levels.","راجع سعر السهم واحسب مستويات الأسعار."),
"risk_desc":("Calculate position size and planned trade exposure.","احسب حجم الصفقة والمخاطرة المتوقعة."),
"transparency":("Platform data transparency","شفافية بيانات المنصة"),
"us_kicker":("UNITED STATES","الولايات المتحدة"), "us_title":("US Market","السوق الأمريكي"),
"us_desc2":("A dedicated research workspace for US equities and market proxies.","مساحة مستقلة لمتابعة الأسهم الأمريكية وصناديق المؤشرات."),
"market_overview":("Market overview","نظرة عامة على السوق"), "proxy_note":("ETF proxies — not official index values.","صناديق بديلة وليست القيم الرسمية للمؤشرات."),
"ticker_lookup":("US stock lookup","البحث عن سهم أمريكي"), "ticker":("Ticker symbol","رمز السهم"),
"prepare":("Prepare stock analysis","الانتقال لتحليل السهم"), "enter_ticker":("Please enter a ticker symbol.","من فضلك أدخل رمز السهم."),
"options_kicker":("US DERIVATIVES","مشتقات السوق الأمريكي"), "options_title":("Options Scanner","ماسح الأوبشن"),
"options_desc2":("Search available option snapshots for a US underlying symbol.","ابحث عن بيانات عقود الأوبشن المتاحة للسهم الأمريكي."),
"underlying":("Underlying ticker","رمز السهم الأساسي"), "contract_type":("Contract type","نوع العقد"),
"call":("Call","كول"), "put":("Put","بوت"), "min_premium":("Minimum premium ($)","أقل سعر للعقد بالدولار"),
"max_premium":("Maximum premium ($)","أعلى سعر للعقد بالدولار"), "expiration":("Expiration date","تاريخ الانتهاء"),
"risk_profile":("Preferred risk profile","مستوى المخاطرة المفضل"),
"conservative":("Conservative","متحفظ"), "moderate":("Moderate","متوسط"), "aggressive":("Aggressive","مرتفع"),
"scan":("Scan contracts","ابحث عن العقود"), "saudi_kicker":("SAUDI EXCHANGE","السوق السعودي"),
"saudi_title":("Saudi Market","السوق السعودي"), "saudi_desc2":("A dedicated workspace for Tadawul-listed stocks.","مساحة مستقلة للأسهم المدرجة في تداول."),
"saudi_lookup":("Saudi stock lookup","البحث عن سهم سعودي"), "saudi_symbol":("Saudi stock code","رمز السهم السعودي"),
"prepare_saudi":("Prepare Saudi stock analysis","الانتقال لتحليل السهم السعودي"),
"stock_kicker":("RESEARCH WORKSPACE","مساحة التحليل"), "stock_title":("Stock Analysis","تحليل الأسهم"),
"stock_desc":("Review a verified quote and calculate long or short price levels.","راجع السعر المتاح واحسب مستويات صفقة شراء أو بيع."),
"market":("Select market","اختر السوق"), "entry":("Entry price","سعر الدخول"),
"target":("Target price","السعر المستهدف"), "stop":("Stop-loss price","سعر وقف الخسارة"),
"direction":("Position direction","اتجاه الصفقة"), "long":("Long","شراء"), "short":("Short","بيع"),
"calculate":("Calculate price levels","احسب مستويات الأسعار"),
"risk_kicker":("CAPITAL PROTECTION","حماية رأس المال"), "risk_title":("Risk Management","إدارة المخاطر"),
"risk_desc":("Understand your potential exposure before considering a trade.","افهم حجم المخاطرة قبل التفكير في الصفقة."),
"capital":("Account capital","رأس المال"), "risk_pct":("Risk per trade (%)","نسبة المخاطرة في الصفقة (%)"),
"calculate_risk":("Calculate risk","احسب المخاطرة"),
"about_kicker":("ABOUT THE PLATFORM","عن المنصة"), "about_title":("About RASD","عن RASD"),
"about_desc":("Market research and risk-awareness workspace.","مساحة لمتابعة الأسواق والبحث وإدارة المخاطر."),
"saved":("Saved search criteria","معايير البحث المحفوظة"),
"no_data":("No verified data returned. Check API credentials, symbol and provider access.","لم تصل بيانات موثوقة. راجع مفاتيح API ورمز السهم وصلاحية المزود."),
"missing":("API keys are not configured. Add them in Streamlit Secrets.","مفاتيح API غير مضافة. أضفها في Streamlit Secrets."),
"api_error":("Data provider request failed","فشل الاتصال بمزود البيانات"),
"not_advice":("Research tool only. Not investment advice and does not execute trades.","أداة بحث فقط، وليست توصية استثمارية ولا تنفذ صفقات."),
"fetch":("Fetch verified quote","جلب السعر من مزود البيانات"),
"price_levels":("Price levels","مستويات الأسعار"),
"premium_error":("Maximum premium must be greater than or equal to minimum premium.","يجب أن يكون الحد الأقصى أكبر من أو يساوي الحد الأدنى."),
"no_contracts":("No contracts matched. Try a later expiry or wider premium range.","لا توجد عقود مطابقة. جرّب تاريخًا أبعد أو نطاق سعر أوسع."),
"long_rule":("For a long setup, Stop < Entry < Target.","في الشراء يجب أن يكون وقف الخسارة أقل من الدخول والهدف أعلى منه."),
"short_rule":("For a short setup, Target < Entry < Stop.","في البيع يجب أن يكون الهدف أقل من الدخول ووقف الخسارة أعلى منه."),
"positive":("Enter positive prices.","أدخل أسعارًا أكبر من صفر."),
"risk_rule":("Check stop-loss: below entry for Long, above entry for Short.","راجع وقف الخسارة: أقل من الدخول للشراء وأعلى منه للبيع."),
"quantity":("Quantity","الكمية"), "position_value":("Position value","قيمة المركز"),
"capital_warning":("Position value exceeds account capital.","قيمة المركز تتجاوز رأس المال."),
"risk_excludes":("Excludes fees, slippage, gaps and currency conversion.","لا يشمل الحساب العمولات والانزلاق والفجوات وتحويل العملات."),
"max_risk":("Maximum planned risk","أقصى مخاطرة مخططة"),
"about_sep":("Market separation","فصل الأسواق"), "about_sep_desc":("US, Saudi and options workspaces are kept distinct.","مساحات السوق الأمريكي والسعودي والأوبشن منفصلة."),
"about_data":("Data transparency","شفافية البيانات"), "about_data_desc":("Prices show their source and timestamp where available.","تُعرض الأسعار مع مصدرها ووقت تحديثها متى توفرت."),
"about_risk":("Risk awareness","إدارة المخاطر"), "about_risk_desc":("Tools calculate exposure; they do not execute trades.","الأدوات تحسب المخاطرة ولا تنفذ صفقات."),
"ai_note":("AI analysis is not connected in this version.","الذكاء الاصطناعي غير مربوط في هذه النسخة."),
"saudi_note":("Confirm SAHMK endpoint and response format against your API documentation.","تأكد من رابط SAHMK وشكل الاستجابة من توثيق الخدمة.")
}
def tr(k):
    pair = T.get(k, (k, k))
    return pair[1] if LANG else pair[0]

# ---------------- ARCTIC GLASS DESIGN ----------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Cairo:wght@400;500;600;700;800&display=swap');
html,body,[class*="css"]{{font-family:{'Cairo' if LANG else 'Inter'},sans-serif;}}
.stApp{{background:radial-gradient(circle at 10% 5%,rgba(130,220,240,.16),transparent 30%),linear-gradient(135deg,#f9fcfd,#edf7fa,#f9fcfd);color:#19394b;}}
.block-container{{max-width:1450px;padding-top:2rem;padding-bottom:3rem;}}
[data-testid="stSidebar"]{{background:linear-gradient(180deg,#fff,#eff8fb);border-right:1px solid #dcebf1;}}
.brand{{color:#18394b;font-size:35px;font-weight:800;letter-spacing:5px;}}
.brand-sub{{color:#91a8b4;font-size:9px;font-weight:700;letter-spacing:2px;}}
.brand-line{{height:4px;width:48px;border-radius:10px;margin:13px 0 25px;background:linear-gradient(90deg,#4cb9d8,#b1e9f3);}}
.eyebrow{{color:#269bb9;font-size:10px;font-weight:800;letter-spacing:2px;margin-bottom:10px;}}
.hero{{background:linear-gradient(120deg,#fff,#ebf8fc);border:1px solid #d8eaf0;border-radius:24px;padding:30px;box-shadow:0 12px 35px rgba(41,104,130,.06);margin-bottom:24px;}}
.hero h1{{color:#17384b;font-size:clamp(27px,4vw,42px);font-weight:800;letter-spacing:-1px;margin:0 0 10px;}}
.hero p{{color:#718895;font-size:13px;line-height:1.8;margin:0;}}
.section-title{{color:#19394b;font-size:22px;font-weight:800;margin:25px 0 5px;}}
.section-subtitle{{color:#8195a0;font-size:12px;margin-bottom:18px;}}
.glass-card{{background:rgba(255,255,255,.88);border:1px solid #dcebf1;border-radius:18px;padding:20px;box-shadow:0 7px 22px rgba(40,93,115,.045);min-height:140px;margin-bottom:13px;}}
.glass-card h3{{color:#19394b;font-size:16px;margin:8px 0;font-weight:750;}}
.glass-card p{{color:#748b99;font-size:12px;line-height:1.8;margin:0;}}
.card-icon{{color:#299dbb;font-size:21px;}}
.market-card{{background:linear-gradient(145deg,#fff,#eff9fc);border:1px solid #d7eaf0;border-radius:22px;padding:25px;min-height:220px;box-shadow:0 9px 25px rgba(41,104,130,.05);}}
.market-label{{color:#269bb9;font-size:10px;font-weight:800;letter-spacing:2px;}}
.market-card h2{{color:#17384b;font-size:25px;font-weight:800;margin:12px 0;}}
.market-card p{{color:#738995;font-size:12px;line-height:1.8;}}
.status-pill{{display:inline-block;background:#fff7e9;border:1px solid #f0e0bd;color:#98732e;padding:6px 11px;border-radius:20px;font-size:9px;font-weight:800;}}
.metric-box{{background:white;border:1px solid #dcebf1;border-radius:15px;padding:16px;margin-bottom:12px;}}
.metric-label{{color:#7a909c;font-size:11px;font-weight:600;}}
.metric-value{{color:#1c4054;font-size:22px;font-weight:800;margin-top:6px;}}
.stButton>button{{background:linear-gradient(100deg,#42afd0,#70cce0);color:white;border:0;border-radius:11px;padding:10px 16px;font-weight:700;}}
.stButton>button:hover{{background:linear-gradient(100deg,#218eae,#54b9d9);color:white;border:0;}}
[data-testid="stMetric"]{{background:white;border:1px solid #dfedf2;padding:14px;border-radius:14px;}}
hr{{border-color:#dfebf0!important;}} footer,#MainMenu{{visibility:hidden;}}
@media(max-width:700px){{.block-container{{padding:1rem}}.hero{{padding:21px}}.hero h1{{font-size:27px}}.brand{{font-size:29px}}}}
</style>
""", unsafe_allow_html=True)

# ---------------- PROVIDERS ----------------
def secret(section, key):
    try:
        return st.secrets.get(section, {}).get(key, "")
    except Exception:
        return ""

ALPACA_KEY = secret("alpaca", "api_key")
ALPACA_SECRET = secret("alpaca", "api_secret")
SAHMK_KEY = secret("sahmk", "api_key")

def get_json(url, headers=None, params=None):
    response = requests.get(url, headers=headers or {}, params=params or {}, timeout=20)
    response.raise_for_status()
    return response.json()

@st.cache_data(ttl=60, show_spinner=False)
def alpaca_trade(symbol):
    if not ALPACA_KEY or not ALPACA_SECRET:
        return None, "missing"
    headers = {"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET}
    try:
        result = get_json(f"https://data.alpaca.markets/v2/stocks/{symbol}/trades/latest", headers, {"feed":"iex"})
        return result.get("trade"), None
    except Exception as e:
        return None, str(e)

@st.cache_data(ttl=60, show_spinner=False)
def alpaca_options(symbol):
    if not ALPACA_KEY or not ALPACA_SECRET:
        return None, "missing"
    headers = {"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET}
    try:
        result = get_json(f"https://data.alpaca.markets/v1beta1/options/snapshots/{symbol}", headers,
                          {"feed":"indicative","limit":1000})
        return result.get("snapshots", {}), None
    except Exception as e:
        return None, str(e)

@st.cache_data(ttl=300, show_spinner=False)
def sahmk_quote(symbol):
    if not SAHMK_KEY:
        return None, "missing"
    try:
        return get_json(f"https://api.sahmk.sa/api/v1/quote/{symbol}/", {"X-API-Key":SAHMK_KEY}), None
    except Exception as e:
        return None, str(e)

@st.cache_data(ttl=300, show_spinner=False)
def sahmk_summary():
    if not SAHMK_KEY:
        return None, "missing"
    try:
        return get_json("https://api.sahmk.sa/api/v1/market/summary/", {"X-API-Key":SAHMK_KEY}), None
    except Exception as e:
        return None, str(e)

def hero(kicker, title, desc):
    st.markdown(f'<div class="hero" dir="{DIR}"><div class="eyebrow">{kicker}</div><h1>{title}</h1><p>{desc}</p></div>', unsafe_allow_html=True)
def card(icon, title, desc):
    st.markdown(f'<div class="glass-card" dir="{DIR}"><div class="card-icon">{icon}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
def metric(label, value, note=""):
    st.markdown(f'<div class="metric-box" dir="{DIR}"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div style="color:#91a3ad;font-size:10px;margin-top:5px;">{note}</div></div>', unsafe_allow_html=True)
def provider_error(error):
    if error == "missing":
        st.warning(tr("missing"))
    elif error:
        st.error(f"{tr('api_error')}: {error}")
    else:
        st.info(tr("no_data"))
def go(page):
    st.session_state.nav_page = page
    st.rerun()
def parse_occ(symbol):
    match = re.search(r"(\d{6})([CP])(\d{8})$", symbol)
    if not match:
        return None
    try:
        expiry = date(2000+int(match.group(1)[:2]), int(match.group(1)[2:4]), int(match.group(1)[4:6]))
        return expiry, match.group(2), int(match.group(3))/1000
    except ValueError:
        return None

# ---------------- SIDEBAR ----------------
PAGES = ["Overview","US Market","Options Scanner","Saudi Market","Stock Analysis","Risk Management","About RASD"]
PAGE_KEYS = ["overview","us","options","saudi","analysis","risk","about"]
LABELS = [tr(k) for k in PAGE_KEYS]
LABEL_MAP = dict(zip(LABELS, PAGES))
with st.sidebar:
    st.markdown('<div class="brand">RASD</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="brand-sub">{tr("brand_sub")}</div><div class="brand-line"></div>', unsafe_allow_html=True)
    lang = st.selectbox(tr("language"), ["English","العربية"], index=1 if LANG else 0, key="lang_picker")
    if lang != st.session_state.language:
        st.session_state.language = lang
        st.rerun()
    st.markdown(f'<div class="eyebrow">{tr("workspace")}</div>', unsafe_allow_html=True)
    if st.session_state.nav_page not in PAGES:
        st.session_state.nav_page = "Overview"
    selected = st.radio("Navigation", LABELS, index=PAGES.index(st.session_state.nav_page), label_visibility="collapsed")
    st.session_state.nav_page = LABEL_MAP[selected]
    st.markdown("---")
    st.caption(tr("feed"))
    st.caption(f"US / Options: {tr('configured') if ALPACA_KEY and ALPACA_SECRET else tr('not_configured')}")
    st.caption(f"Saudi: {tr('configured') if SAHMK_KEY else tr('not_configured')}")
    st.markdown("---")
    st.caption("RASD © 2026")
    st.caption(tr("tagline"))

page = st.session_state.nav_page

# ================= OVERVIEW =================
if page == "Overview":
    hero(tr("overview_kicker"),tr("overview_title"),tr("overview_desc"))
    st.markdown(f'<div class="section-title">{tr("choose")}</div><div class="section-subtitle">{tr("separate")}</div>',unsafe_allow_html=True)
    l,r=st.columns(2)
    with l:
        st.markdown(f'<div class="market-card" dir="{DIR}"><div class="market-label">{tr("global")}</div><h2>{tr("us")}</h2><p>{tr("us_desc")}</p><span class="status-pill">{tr("configured") if ALPACA_KEY and ALPACA_SECRET else tr("not_configured")}</span></div>',unsafe_allow_html=True)
        if st.button(tr("explore_us"),use_container_width=True): go("US Market")
    with r:
        st.markdown(f'<div class="market-card" dir="{DIR}"><div class="market-label">{tr("saudi_exchange")}</div><h2>{tr("saudi")}</h2><p>{tr("saudi_desc")}</p><span class="status-pill">{tr("configured") if SAHMK_KEY else tr("not_configured")}</span></div>',unsafe_allow_html=True)
        if st.button(tr("explore_saudi"),use_container_width=True): go("Saudi Market")
    st.markdown(f'<div class="section-title">{tr("tools")}</div>',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    with a: card("⌕",tr("options"),tr("options_desc"))
    with b: card("◈",tr("analysis"),tr("analysis_desc"))
    with c: card("◇",tr("risk"),tr("risk_desc"))
    st.markdown("---")
    st.markdown(f"**{tr('transparency')}**")
    st.caption(tr("not_advice"))

# ================= US MARKET =================
elif page == "US Market":
    hero(tr("us_kicker"),tr("us_title"),tr("us_desc2"))
    st.markdown(f'<div class="section-title">{tr("market_overview")}</div>',unsafe_allow_html=True)
    st.caption(tr("proxy_note"))
    cols=st.columns(3)
    for col,(sym,label) in zip(cols,[("SPY","S&P 500 ETF proxy"),("QQQ","Nasdaq-100 ETF proxy"),("DIA","Dow ETF proxy")]):
        with col:
            trade,err=alpaca_trade(sym)
            metric(sym,f"${float(trade['p']):,.2f}" if trade and trade.get("p") is not None else "—",
                   "Alpaca IEX · "+label if trade else label)
            if err and err!="missing": st.caption(err)
    st.markdown(f'<div class="section-title">{tr("ticker_lookup")}</div>',unsafe_allow_html=True)
    symbol=st.text_input(tr("ticker"),placeholder="AAPL, NVDA, TSLA",key="us_symbol")
    if st.button(tr("prepare"),use_container_width=True):
        if symbol.strip():
            st.session_state.selected_symbol=symbol.strip().upper()
            st.session_state.selected_market="US"
            go("Stock Analysis")
        else: st.warning(tr("enter_ticker"))
    st.caption(tr("not_advice"))

# ================= OPTIONS SCANNER =================
elif page == "Options Scanner":
    hero(tr("options_kicker"),tr("options_title"),tr("options_desc2"))
    l,r=st.columns(2)
    with l:
        ticker=st.text_input(tr("underlying"),placeholder="NVDA",key="opt_symbol").strip().upper()
        type_label=st.selectbox(tr("contract_type"),[tr("call"),tr("put")])
        cp="C" if type_label==tr("call") else "P"
        min_p=st.number_input(tr("min_premium"),min_value=0.0,value=0.10,step=0.05)
    with r:
        expiry=st.date_input(tr("expiration"),value=date.today())
        max_p=st.number_input(tr("max_premium"),min_value=0.0,value=5.0,step=0.25)
        profile=st.selectbox(tr("risk_profile"),[tr("conservative"),tr("moderate"),tr("aggressive")])
    if st.button(tr("scan"),use_container_width=True):
        if not ticker: st.warning(tr("enter_ticker"))
        elif max_p<min_p: st.error(tr("premium_error"))
        else:
            st.session_state.scanner_filters={"ticker":ticker,"type":cp,"expiration":str(expiry),"min":min_p,"max":max_p,"risk":profile}
            snapshots,err=alpaca_options(ticker)
            if err: provider_error(err)
            else:
                rows=[]
                for contract,snap in (snapshots or {}).items():
                    parsed=parse_occ(contract)
                    if not parsed: continue
                    exp,kind,strike=parsed
                    trade=snap.get("latestTrade") or {}
                    quote=snap.get("latestQuote") or {}
                    greeks=snap.get("greeks") or {}
                    premium=trade.get("p")
                    if kind==cp and exp>=expiry and premium is not None and min_p<=float(premium)<=max_p:
                        rows.append({"Contract":contract,"Expiry":str(exp),"Type":kind,"Strike":strike,
                                     "Last":premium,"Bid":quote.get("bp"),"Ask":quote.get("ap"),
                                     "Delta":greeks.get("delta"),"Gamma":greeks.get("gamma"),
                                     "Theta":greeks.get("theta"),"Vega":greeks.get("vega")})
                if rows: st.dataframe(rows,use_container_width=True,hide_index=True)
                else: st.info(tr("no_contracts"))
    if st.session_state.scanner_filters:
        st.markdown(f"**{tr('saved')}**")
        st.json(st.session_state.scanner_filters)
    st.caption("Alpaca indicative options data is not a full OPRA real-time feed.")

# ================= SAUDI MARKET =================
elif page == "Saudi Market":
    hero(tr("saudi_kicker"),tr("saudi_title"),tr("saudi_desc2"))
    st.markdown(f'<div class="section-title">{tr("market_overview")}</div>',unsafe_allow_html=True)
    summary,err=sahmk_summary()
    if err: provider_error(err)
    elif summary: st.json(summary)
    else: st.info(tr("no_data"))
    st.markdown(f'<div class="section-title">{tr("saudi_lookup")}</div>',unsafe_allow_html=True)
    symbol=st.text_input(tr("saudi_symbol"),placeholder="2222",key="saudi_symbol_input")
    x,y=st.columns(2)
    with x:
        if st.button(tr("prepare_saudi"),use_container_width=True):
            if symbol.strip():
                st.session_state.selected_symbol=symbol.strip().upper()
                st.session_state.selected_market="Saudi"
                go("Stock Analysis")
            else: st.warning(tr("enter_ticker"))
    with y:
        if st.button(tr("fetch"),use_container_width=True):
            if symbol.strip():
                quote,err=sahmk_quote(symbol.strip().upper())
                if err: provider_error(err)
                elif quote: st.json(quote)
                else: st.info(tr("no_data"))
            else: st.warning(tr("enter_ticker"))
    st.caption(tr("saudi_note"))

# ================= STOCK ANALYSIS =================
elif page == "Stock Analysis":
    hero(tr("stock_kicker"),tr("stock_title"),tr("stock_desc"))
    market_options=["US Market","Saudi Market"]
    idx=0 if st.session_state.selected_market=="US" else 1
    market=st.selectbox(tr("market"),market_options,index=idx)
    market_code="US" if market=="US Market" else "Saudi"
    symbol=st.text_input("Ticker / رمز السهم",value=st.session_state.selected_symbol).strip().upper()
    if st.button(tr("fetch"),key="analysis_fetch"):
        if not symbol: st.warning(tr("enter_ticker"))
        elif market_code=="US":
            trade,err=alpaca_trade(symbol)
            if err: provider_error(err)
            elif trade:
                st.success(f"{symbol}: ${float(trade.get('p',0)):,.2f}")
                st.caption(f"Alpaca IEX · {trade.get('t','')}")
            else: st.info(tr("no_data"))
        else:
            quote,err=sahmk_quote(symbol)
            if err: provider_error(err)
            elif quote: st.json(quote)
            else: st.info(tr("no_data"))
    st.markdown(f'<div class="section-title">{tr("price_levels")}</div>',unsafe_allow_html=True)
    direction_label=st.selectbox(tr("direction"),[tr("long"),tr("short")])
    direction="Long" if direction_label==tr("long") else "Short"
    a,b,c=st.columns(3)
    with a: entry=st.number_input(tr("entry"),min_value=0.0,value=0.0,step=0.01,key="an_entry")
    with b: target=st.number_input(tr("target"),min_value=0.0,value=0.0,step=0.01,key="an_target")
    with c: stop=st.number_input(tr("stop"),min_value=0.0,value=0.0,step=0.01,key="an_stop")
    if st.button(tr("calculate"),use_container_width=True):
        if not symbol: st.warning(tr("enter_ticker"))
        elif min(entry,target,stop)<=0: st.warning(tr("positive"))
        elif direction=="Long" and not stop<entry<target: st.warning(tr("long_rule"))
        elif direction=="Short" and not target<entry<stop: st.warning(tr("short_rule"))
        else:
            reward=abs(target-entry); risk=abs(entry-stop)
            x,y,z=st.columns(3)
            with x: st.metric("Target move",f"{reward/entry*100:.2f}%")
            with y: st.metric("Stop distance",f"{risk/entry*100:.2f}%")
            with z: st.metric("Reward / Risk",f"1 : {reward/risk:.2f}")
            st.caption(tr("not_advice"))
    st.info(tr("ai_note"))

# ================= RISK MANAGEMENT =================
elif page == "Risk Management":
    hero(tr("risk_kicker"),tr("risk_title"),tr("risk_desc"))
    st.markdown(f'<div class="section-title">{tr("risk_title")}</div>',unsafe_allow_html=True)
    l,r=st.columns(2)
    with l:
        capital=st.number_input(tr("capital"),min_value=0.0,value=10000.0,step=500.0)
        risk_pct=st.number_input(tr("risk_pct"),min_value=0.1,max_value=100.0,value=1.0,step=0.1)
        direction_label=st.selectbox(tr("direction"),[tr("long"),tr("short")],key="risk_direction")
    with r:
        entry=st.number_input(tr("entry"),min_value=0.0,value=10.0,step=0.1,key="risk_entry")
        stop=st.number_input(tr("stop"),min_value=0.0,value=9.5,step=0.1,key="risk_stop")
    qty_input=st.number_input("Optional quantity (0 = calculate) / كمية اختيارية",min_value=0,value=0,step=1)
    if st.button(tr("calculate_risk"),use_container_width=True):
        direction="Long" if direction_label==tr("long") else "Short"
        valid=(stop<entry) if direction=="Long" else (stop>entry)
        if capital<=0 or entry<=0 or stop<=0: st.error(tr("positive"))
        elif not valid: st.error(tr("risk_rule"))
        else:
            max_risk=capital*risk_pct/100
            per_share=abs(entry-stop)
            qty=qty_input if qty_input>0 else int(max_risk/per_share)
            position=qty*entry
            actual_risk=qty*per_share
            x,y,z=st.columns(3)
            with x: st.metric(tr("max_risk"),f"{max_risk:,.2f}")
            with y: st.metric(tr("quantity"),f"{qty:,}")
            with z: st.metric(tr("position_value"),f"{position:,.2f}")
            st.metric("Risk for selected quantity",f"{actual_risk:,.2f}")
            if position>capital: st.warning(tr("capital_warning"))
            if actual_risk>max_risk: st.warning("Selected quantity exceeds the risk limit.")
            st.caption(tr("risk_excludes"))
            st.caption(tr("not_advice"))

# ================= ABOUT RASD =================
elif page == "About RASD":
    hero(tr("about_kicker"),tr("about_title"),tr("about_desc"))
    a,b,c=st.columns(3)
    with a: card("◈",tr("about_sep"),tr("about_sep_desc"))
    with b: card("⌁",tr("about_data"),tr("about_data_desc"))
    with c: card("◇",tr("about_risk"),tr("about_risk_desc"))
    st.markdown("---")
    st.markdown(f"**{tr('transparency')}**")
    st.caption(tr("not_advice"))
    st.info(tr("ai_note"))
