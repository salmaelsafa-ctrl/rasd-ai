
import streamlit as st

st.set_page_config(
    page_title="RASD | رصد",
    page_icon="📡",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

:root {
 --bg:#0B0E13;
 --panel:#141A23;
 --gold:#D8B568;
 --green:#27C58B;
 --red:#F06470;
 --muted:#929BAA;
}
html, body, [class*="css"] {
 font-family:'Cairo',sans-serif !important;
}
.stApp {
 background:var(--bg);
 color:#F4F5F7;
}
.block-container {
 max-width:1200px;
 padding:2rem 1.4rem 4rem;
}
h1,h2,h3 {
 color:#F5F5F5 !important;
 font-family:'Cairo',sans-serif !important;
}
h1 {font-size:36px !important;font-weight:800 !important;}
h2 {font-size:25px !important;}
h3 {font-size:19px !important;}
p,label,span {font-size:15px;}
.hero {
 background:linear-gradient(120deg,#1D2530,#111720);
 border:1px solid #343C49;
 border-radius:22px;
 padding:25px;
 margin-bottom:24px;
}
.brand {
 color:var(--gold);
 font-size:34px;
 font-weight:800;
 letter-spacing:1px;
}
.tagline {color:#C1C7D0;font-size:16px;}
.section {
 color:var(--gold);
 font-size:23px;
 font-weight:800;
 margin:28px 0 15px;
}
.market-card {
 background:var(--panel);
 border:1px solid #293342;
 border-radius:16px;
 padding:18px;
 min-height:110px;
}
.market-name {color:var(--muted);font-size:13px;}
.market-value {color:#F4F5F7;font-size:20px;font-weight:700;margin-top:8px;}
.market-note {color:var(--muted);font-size:12px;}
.stTabs [data-baseweb="tab-list"] {
 background:#141A23;
 border-radius:12px;
 padding:6px;
 gap:5px;
}
.stTabs [data-baseweb="tab"] {
 color:#C4CBD4;
 border-radius:8px;
}
.stTabs [aria-selected="true"] {
 background:#D8B568 !important;
 color:#101318 !important;
}
.stButton button {
 background:var(--gold);
 color:#11151B;
 border:0;
 border-radius:10px;
 font-weight:700;
 min-height:44px;
 width:100%;
}
.stSelectbox div[data-baseweb="select"],
.stTextInput input,
.stNumberInput input {
 background:#171E29;
 border-color:#344051;
 color:white;
 border-radius:10px;
 min-height:44px;
}
.stAlert {
 border-radius:12px;
}
.footer {
 border-top:1px solid #303744;
 padding:25px 0;
 text-align:center;
 color:#8E98A8;
 font-size:13px;
 margin-top:40px;
}
@media(max-width:640px) {
 .block-container {
  padding:1.2rem .8rem 3rem;
 }
 h1 {font-size:27px !important;}
 h2 {font-size:21px !important;}
 .hero {padding:19px;border-radius:16px;}
 .brand {font-size:28px;}
 .market-card {padding:13px;min-height:95px;}
 .market-value {font-size:17px;}
 .section {font-size:20px;}
 p,label,span {font-size:14px;}
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="hero">
 <div class="brand">📡 RASD | رصد</div>
 <div class="tagline">راقب السوق. اكتشف الفرصة.</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section">نظرة عامة على الأسواق</div>',
            unsafe_allow_html=True)

market = st.radio(
    "السوق",
    ["🇺🇸 الأمريكي", "🇸🇦 السعودي"],
    horizontal=True,
    label_visibility="collapsed"
)

if "الأمريكي" in market:
    cards = [
        ("S&P 500","SPX"),
        ("NASDAQ","NASDAQ"),
        ("NASDAQ 100","QQQ"),
        ("VOLATILITY","VIX")
    ]
else:
    cards = [
        ("المؤشر العام","TASI"),
        ("السوق السعودي","Tadawul"),
        ("الأسهم","Stocks"),
        ("السيولة","Liquidity")
    ]

cols = st.columns(2)
for i, (name, symbol) in enumerate(cards):
    with cols[i % 2]:
        st.markdown(f"""
        <div class="market-card">
         <div class="market-name">{name}</div>
         <div class="market-value">{symbol}</div>
         <div class="market-note">بانتظار ربط الأسعار الحقيقية</div>
        </div>
        """, unsafe_allow_html=True)

st.info("الأسعار الحقيقية والتحليلات المباشرة لم يتم ربطها بعد.")

st.markdown('<div class="section">مركز التحليل والتداول</div>',
            unsafe_allow_html=True)

t1,t2,t3,t4 = st.tabs([
    "📊 السوق",
    "🎯 العقود",
    "📈 الأسهم",
    "🛡️ المخاطر"
])

with t1:
    st.subheader("تحليل اتجاه السوق")
    index = st.selectbox(
        "اختاري المؤشر",
        ["SPX","NASDAQ","QQQ","VIX","TASI"]
    )
    st.markdown(f"""
    <div class="market-card">
     <div class="market-name">المؤشر المختار</div>
     <div class="market-value">{index}</div>
     <div class="market-note">التحليل ينتظر بيانات السوق المباشرة</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("سيتم إضافة الاتجاه والدعم والمقاومة والزخم.")

with t2:
    st.subheader("ماسح عقود الخيارات")
    ticker = st.selectbox(
        "السهم",
        ["SPY","QQQ","NVDA","TSLA","AAPL"]
    )
    side = st.selectbox("نوع العقد",["Call","Put","الاثنان"])
    duration = st.selectbox(
        "الانتهاء",
        ["0DTE","أسبوع","أسبوعان","شهر"]
    )
    if st.button("🔍 فحص الفرص"):
        st.warning("الماسح لم يتصل بسلاسل العقود الحقيقية بعد.")
    st.caption("سيشمل الماسح لاحقاً سعر العقد وStrike وVolume وOpen Interest وGreeks.")

with t3:
    st.subheader("تحليل الأسهم")
    ticker_stock = st.text_input(
        "رمز السهم",
        placeholder="مثال: NVDA أو 2222"
    )
    if st.button("تحليل السهم"):
        if ticker_stock.strip():
            st.info("تم تسجيل الرمز. التحليل ينتظر ربط بيانات الأسعار.")
        else:
            st.warning("اكتبي رمز السهم.")

with t4:
    st.subheader("حاسبة إدارة المخاطر")
    capital = st.number_input(
        "رأس المال بالدولار",
        min_value=0.0,
        value=1000.0,
        step=100.0
    )
    risk = st.slider(
        "المخاطرة المخططة للصفقة %",
        0.5,5.0,1.0,0.5
    )
    st.metric(
        "المبلغ المعرض للمخاطرة",
        f"${capital*risk/100:,.2f}"
    )
    st.caption("حساب تخطيطي وليس ضماناً لعدم الخسارة.")

st.markdown("""
<div class="footer">
 RASD | رصد<br>
 راقب السوق. اكتشف الفرصة.<br>
 © 2026
</div>
""", unsafe_allow_html=True)
