
import streamlit as st

st.set_page_config(
    page_title="RASD | رصد",
    page_icon="📡",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0B0D10;
    color: #F5F5F5;
}
h1, h2, h3 {
    color: #D5AC55 !important;
}
[data-testid="stMetric"] {
    background: #171B22;
    border: 1px solid #A98743;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("📡 RASD | رَصْد")
st.caption("راقب السوق. اكتشف الفرصة.")
st.divider()

st.sidebar.title("RASD MENU")
page = st.sidebar.radio(
    "القائمة الرئيسية",
    ["الرئيسية", "ماسح الأسهم", "ماسح العقود", "حاسبة الصفقات"]
)

if page == "الرئيسية":
    st.header("لوحة مراقبة الأسواق")
    st.info("مرحباً بك في رصد. لم يتم ربط بيانات السوق الحقيقية بعد.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🇺🇸 السوق الأمريكي")
        st.write("SPX | NASDAQ | QQQ | VIX")
        st.caption("بانتظار ربط مصدر البيانات")

    with col2:
        st.subheader("🇸🇦 السوق السعودي")
        st.write("TASI | الأسهم السعودية")
        st.caption("بانتظار ربط مصدر البيانات")

    st.divider()
    st.subheader("محركات التحليل")
    st.write("• تحليل اتجاه السوق")
    st.write("• اكتشاف الأسهم النشطة")
    st.write("• فحص عقود CALL و PUT")
    st.write("• إدارة المخاطر")

elif page == "ماسح الأسهم":
    st.header("ماسح الأسهم")
    market = st.selectbox(
        "اختاري السوق",
        ["الأمريكي", "السعودي"]
    )
    symbol = st.text_input("اكتبي رمز السهم")
    if st.button("تحليل السهم"):
        if symbol.strip():
            st.info("سيتم تفعيل التحليل بعد ربط بيانات السوق.")
        else:
            st.warning("اكتبي رمز السهم أولاً.")

elif page == "ماسح العقود":
    st.header("Options Scanner")
    symbol = st.text_input("رمز السهم أو الأصل")
    direction = st.selectbox("نوع العقد", ["CALL", "PUT"])
    st.info("ماسح العقود يحتاج ربط بيانات الأوبشن الحقيقية قبل عرض الترشيحات.")
    st.write("سيتم فحص السيولة و Delta و IV و Open Interest و Theta.")

elif page == "حاسبة الصفقات":
    st.header("حاسبة عقود الأوبشن")
    entry = st.number_input("سعر الدخول", min_value=0.0, value=1.0)
    exit_price = st.number_input("سعر الخروج", min_value=0.0, value=1.5)
    quantity = st.number_input("عدد العقود", min_value=1, value=1, step=1)
    multiplier = st.number_input("مضاعف العقد", min_value=1, value=100)

    if st.button("احسب النتيجة"):
        profit = (exit_price - entry) * quantity * multiplier
        percentage = ((exit_price - entry) / entry) * 100 if entry else 0

        st.metric("الربح أو الخسارة بالدولار", f"${profit:,.2f}")
        st.metric("نسبة التغير", f"{percentage:.2f}%")
        st.caption("الحساب قبل العمولات والرسوم.")
        
st.divider()
st.caption("RASD AI | Market Intelligence | Prototype")
