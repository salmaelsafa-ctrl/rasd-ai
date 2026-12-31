
import streamlit as st

st.set_page_config(
    page_title="RASD | رصد",
    page_icon="📡",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}
.stApp {
    background: #090B10;
    color: #F4F4F4;
}
.block-container {
    max-width: 1400px;
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #D5AC55 !important;
}
[data-testid="stMetric"] {
    background: #151922;
    border: 1px solid #33313A;
    padding: 18px;
    border-radius: 14px;
}
.stButton button {
    background: #C9A34E;
    color: #090B10;
    border: none;
    border-radius: 9px;
    font-weight: bold;
}
div[data-testid="stTabs"] button {
    color: #D5AC55;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
# 📡 RASD | رصد
### راقب السوق. اكتشف الفرصة.
""")

st.divider()

st.markdown("## لوحة مراقبة الأسواق")

market = st.radio(
    "اختاري السوق",
    ["🇺🇸 السوق الأمريكي", "🇸🇦 السوق السعودي"],
    horizontal=True
)

if "الأمريكي" in market:
    st.markdown("### 🇺🇸 US MARKET")
    a, b, c, d = st.columns(4)
    a.metric("S&P 500", "بيانات غير متصلة")
    b.metric("NASDAQ", "بانتظار الربط")
    c.metric("QQQ", "بانتظار الربط")
    d.metric("VIX", "بانتظار الربط")
else:
    st.markdown("### 🇸🇦 SAUDI MARKET")
    a, b, c, d = st.columns(4)
    a.metric("TASI", "بانتظار الربط")
    b.metric("الأسهم", "بانتظار الربط")
    c.metric("السيولة", "بانتظار الربط")
    d.metric("الاتجاه", "غير محدد")

st.info("هذه نسخة أولية. لم يتم ربط بيانات الأسعار الحقيقية حتى الآن.")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 تحليل السوق",
    "🎯 ماسح الفرص",
    "📈 تحليل الأسهم",
    "🛡️ إدارة المخاطر"
])

with tab1:
    st.subheader("تحليل اتجاه السوق")
    st.write("اختاري المؤشر لإعداد التحليل بعد ربط مصدر البيانات.")
    symbol = st.selectbox(
        "المؤشر",
        ["SPX", "NASDAQ", "QQQ", "VIX", "TASI"]
    )
    st.caption("لا توجد إشارة تداول فعلية قبل توفير بيانات السوق.")
    st.metric("المؤشر المختار", symbol)
    st.write("سيتم إضافة تحليل الاتجاه والدعم والمقاومة والزخم هنا.")

with tab2:
    st.subheader("ماسح عقود Options")
    symbol = st.selectbox(
        "السهم",
        ["SPY", "QQQ", "NVDA", "TSLA", "AAPL"],
        key="option_symbol"
    )
    direction = st.selectbox(
        "الاتجاه المطلوب",
        ["Call", "Put", "الاتجاهان"]
    )
    expiry = st.selectbox(
        "مدة العقد",
        ["0DTE", "أسبوع", "أسبوعان", "شهر"]
    )
    if st.button("🔍 ابدأ البحث عن الفرص"):
        st.warning(
            "الماسح في مرحلة التجهيز. "
            "لا توجد بيانات عقود حقيقية متصلة حتى الآن."
        )
    st.caption("سيتم لاحقاً إضافة Strike وPremium وVolume وOpen Interest وGreeks.")

with tab3:
    st.subheader("محلل الأسهم")
    stock = st.text_input(
        "اكتبي رمز السهم",
        placeholder="مثال: NVDA أو 2222"
    )
    if st.button("تحليل السهم"):
        if stock.strip():
            st.info(
                f"تم اختيار {stock.upper()}. "
                "التحليل ينتظر ربط بيانات الأسعار."
            )
        else:
            st.warning("اكتبي رمز السهم أولاً.")

with tab4:
    st.subheader("إدارة المخاطر")
    capital = st.number_input(
        "رأس المال بالدولار",
        min_value=0.0,
        value=1000.0,
        step=100.0
    )
    risk = st.slider(
        "نسبة المخاطرة للصفقة %",
        min_value=0.5,
        max_value=5.0,
        value=1.0,
        step=0.5
    )
    stop = capital * risk / 100
    st.metric("الحد الأقصى للخسارة المخطط لها", f"${stop:.2f}")
    st.caption("حساب توضيحي وليس ضماناً للحد من الخسارة.")

st.divider()

st.markdown("""
<div style="text-align:center; color:#A5A5A5; padding:20px">
RASD © 2026 | راقب السوق. اكتشف الفرصة.
</div>
""", unsafe_allow_html=True)
