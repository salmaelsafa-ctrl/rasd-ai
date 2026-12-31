
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="RASD | رصد",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}
.stApp {
    background: #0B1220;
    color: #F3F5F9;
}
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
[data-testid="stSidebar"] {
    background: #101A2B;
    border-left: 1px solid #26344A;
}
[data-testid="stSidebar"] * {
    color: #E9EDF5;
}
h1, h2, h3 {
    color: #D8B66A !important;
}
p, label, span {
    color: #D8DEE9;
}
.hero {
    background: linear-gradient(120deg, #17263C, #101A2B);
    border: 1px solid #34445B;
    border-radius: 20px;
    padding: 28px;
    margin-bottom: 24px;
    direction: rtl;
}
.hero-title {
    font-size: 38px;
    font-weight: 800;
    color: #E0BC70;
}
.hero-sub {
    font-size: 16px;
    color: #AAB7C9;
    margin-top: 8px;
}
.gold-line {
    height: 2px;
    background: linear-gradient(90deg, transparent, #D8B66A, transparent);
    margin: 24px 0;
}
.section-title {
    color: #D8B66A;
    font-size: 22px;
    font-weight: 700;
    direction: rtl;
    margin: 20px 0 14px 0;
}
.metric-card {
    background: #142137;
    border: 1px solid #30425B;
    border-radius: 15px;
    padding: 18px;
    text-align: right;
    min-height: 115px;
}
.metric-label {
    color: #9EADC1;
    font-size: 13px;
}
.metric-value {
    color: #F4F6FA;
    font-size: 23px;
    font-weight: 700;
    margin-top: 9px;
}
.metric-note {
    color: #D8B66A;
    font-size: 12px;
    margin-top: 5px;
}
.info-card {
    background: #142137;
    border: 1px solid #30425B;
    border-radius: 16px;
    padding: 20px;
    direction: rtl;
    margin-bottom: 12px;
}
div.stButton > button {
    background: #D8B66A;
    color: #101827;
    border: none;
    border-radius: 10px;
    font-family: 'Cairo', sans-serif;
    font-weight: 700;
    min-height: 45px;
    width: 100%;
}
div.stButton > button:hover {
    background: #F0D18A;
    color: #101827;
    border: none;
}
.stTextInput input, .stSelectbox div[data-baseweb="select"] {
    background: #17263C;
    color: white;
    border-radius: 9px;
}
div[data-testid="stMetric"] {
    background: #142137;
    border: 1px solid #30425B;
    border-radius: 12px;
    padding: 12px;
}
footer {visibility: hidden;}
#MainMenu {visibility: hidden;}
header {background: transparent;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="hero-title">📡 RASD | رصد</div>
    <div class="hero-sub">راقب السوق. اكتشف الفرصة.</div>
    <div class="hero-sub">منصة ذكية لمتابعة الأسواق وتحليل الفرص الاستثمارية</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 📡 RASD")
    st.caption("مركز مراقبة الأسواق")
    st.markdown("---")
    page = st.radio(
        "القائمة الرئيسية",
        ["الرئيسية", "مراقبة الأسواق", "تحليل سهم", "إدارة المخاطر", "عن المنصة"]
    )
    st.markdown("---")
    st.caption("RASD © 2026")

if page == "الرئيسية":
    st.markdown('<div class="section-title">نظرة عامة على الأسواق</div>', unsafe_allow_html=True)

    a, b, c = st.columns(3)
    cards = [
        ("السوق الأمريكي", "US MARKET", "SPX · NASDAQ · QQQ"),
        ("السوق السعودي", "SAUDI MARKET", "TASI · الأسهم السعودية"),
        ("حالة المنصة", "SYSTEM STATUS", "واجهة تجريبية")
    ]
    for col, item in zip([a, b, c], cards):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{item[0]}</div>
                <div class="metric-value">{item[1]}</div>
                <div class="metric-note">{item[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">لوحة متابعة السوق</div>', unsafe_allow_html=True)

    left, right = st.columns(2)
    with left:
        st.markdown("""
        <div class="info-card">
            <h3>🇺🇸 السوق الأمريكي</h3>
            <p>مؤشرات المتابعة</p>
            <p>• S&P 500</p>
            <p>• NASDAQ</p>
            <p>• QQQ</p>
            <p>• VIX</p>
            <p style="color:#D8B66A">بانتظار ربط مصدر الأسعار المباشرة</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="info-card">
            <h3>🇸🇦 السوق السعودي</h3>
            <p>مؤشرات المتابعة</p>
            <p>• تاسي TASI</p>
            <p>• الأسهم القيادية</p>
            <p>• القطاعات</p>
            <p style="color:#D8B66A">بانتظار ربط مصدر الأسعار المباشرة</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">حركة السوق - بيانات توضيحية</div>', unsafe_allow_html=True)
    st.caption("الرسم التالي تجريبي وليس أسعارًا فعلية.")
    st.line_chart({
        "حركة توضيحية": [100, 103, 101, 106, 104, 109, 107, 112, 110, 115]
    })

elif page == "مراقبة الأسواق":
    st.markdown('<div class="section-title">مراقبة الأسواق</div>', unsafe_allow_html=True)
    market = st.selectbox("اختاري السوق", ["السوق الأمريكي", "السوق السعودي"])
    if market == "السوق الأمريكي":
        symbols = ["SPX", "NASDAQ", "QQQ", "VIX", "NVDA", "TSLA", "AAPL"]
    else:
        symbols = ["TASI", "الراجحي", "أرامكو", "معادن", "سابك"]
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.write("الأصول المختارة للمتابعة")
    for symbol in symbols:
        st.write("• " + symbol)
    st.markdown("</div>", unsafe_allow_html=True)
    st.info("سيتم عرض الأسعار الحقيقية بعد إضافة مزود بيانات السوق.")

elif page == "تحليل سهم":
    st.markdown('<div class="section-title">تحليل ومراقبة سهم</div>', unsafe_allow_html=True)
    market = st.selectbox("السوق", ["الأمريكي", "السعودي"])
    symbol = st.text_input("رمز السهم", placeholder="مثال: NVDA أو 2222")
    price = st.number_input("السعر الحالي (اختياري)", min_value=0.0, value=0.0, step=0.01)
    timeframe = st.selectbox("الإطار الزمني", ["لحظي", "15 دقيقة", "ساعة", "يومي", "أسبوعي"])
    if st.button("إضافة للتحليل"):
        if symbol.strip():
            st.success(f"تم إدخال {symbol.upper()} ضمن طلبات التحليل.")
            st.info("التحليل الفني الفعلي يحتاج ربط بيانات السوق ومحرك التحليل.")
        else:
            st.warning("اكتبي رمز السهم أولًا.")

elif page == "إدارة المخاطر":
    st.markdown('<div class="section-title">حاسبة إدارة المخاطر</div>', unsafe_allow_html=True)
    capital = st.number_input("رأس المال", min_value=0.0, value=10000.0, step=500.0)
    risk = st.slider("نسبة المخاطرة في الصفقة (%)", 0.5, 5.0, 1.0, 0.5)
    stop = st.number_input("سعر الدخول", min_value=0.01, value=100.0, step=1.0)
    exit_price = st.number_input("سعر وقف الخسارة", min_value=0.0, value=98.0, step=0.5)
    if st.button("احسب حجم المخاطرة"):
        amount = capital * risk / 100
        difference = abs(stop - exit_price)
        if difference > 0:
            quantity = amount / difference
            st.metric("المبلغ المعرض للمخاطرة", f"{amount:,.2f}")
            st.metric("الكمية التقريبية", f"{quantity:,.2f}")
        else:
            st.warning("سعر الدخول ووقف الخسارة يجب أن يكونا مختلفين.")

elif page == "عن المنصة":
    st.markdown('<div class="section-title">عن RASD</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-card">
        <h2>RASD | رصد</h2>
        <h3>راقب السوق. اكتشف الفرصة.</h3>
        <p>منصة لمتابعة الأسواق الأمريكية والسعودية، وتنظيم أدوات التحليل ومراقبة الفرص.</p>
        <p>نسخة أولية قيد التطوير.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
st.markdown(
    "<center style='color:#8998AD;font-size:12px'>RASD © 2026 | راقب السوق. اكتشف الفرصة.</center>",
    unsafe_allow_html=True
)
