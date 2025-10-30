import streamlit as st
from streamlit_lottie import st_lottie
import requests

# إعداد الصفحة
st.set_page_config(
    page_title="Shawrma King 🌯",
    page_icon="🌯",
    layout="wide",
)

# تحميل أنيميشن Lottie
def load_lottie(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

animation = load_lottie("https://assets9.lottiefiles.com/packages/lf20_0yfsb3a1.json")

# حالة المود (نهاري / ليلي)
if "theme" not in st.session_state:
    st.session_state["theme"] = "dark"

def switch_theme():
    st.session_state["theme"] = "light" if st.session_state["theme"] == "dark" else "dark"

# ألوان المظهر
theme = st.session_state["theme"]
bg_color = "#0e0e0e" if theme == "dark" else "#ffffff"
text_color = "#f5f5f5" if theme == "dark" else "#202020"
gold = "#d4af37"
gray = "#c0c0c0"

# CSS احترافي
st.markdown(f"""
<style>
body {{
    background-color: {bg_color};
    color: {text_color};
    font-family: 'Poppins', sans-serif;
}}
.main-title {{
    color: {gold};
    text-align: center;
    font-size: 64px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 20px;
}}
.subtitle {{
    text-align: center;
    color: {gray};
    font-size: 22px;
    margin-bottom: 20px;
}}
.menu-box {{
    border: 1px solid {gold};
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 10px;
    background: rgba(255, 255, 255, 0.05);
    transition: 0.3s;
}}
.menu-box:hover {{
    background: rgba(255, 215, 0, 0.1);
    transform: scale(1.02);
}}
.price {{
    color: {gold};
    font-weight: bold;
}}
.contact-box {{
    border: 1px solid {gray};
    border-radius: 12px;
    padding: 15px;
    background: rgba(255, 255, 255, 0.07);
}}
.button {{
    background-color: {gold};
    color: black;
    padding: 8px 16px;
    border-radius: 8px;
    font-weight: bold;
    text-decoration: none;
}}
.button:hover {{
    background-color: #f7d86a;
}}
hr {{
    border: none;
    height: 1px;
    background-color: {gold};
    margin: 30px 0;
}}
</style>
""", unsafe_allow_html=True)

# رأس الصفحة
st.markdown("<h1 class='main-title'>🌯 Shawrma King</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>ألذ ساندويشات الشاورما والأكلات السريعة لجميع الأذواق!</p>", unsafe_allow_html=True)

# زر تبديل المود
if st.button("🌓 تبديل المود"):
    switch_theme()
    st.rerun()

# الأنيميشن
st_lottie(animation, speed=1, height=250, key="anim")

# تخطيط الأعمدة
col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.subheader("🍽️ قائمة الطعام")
    menu = {
        "شاورما دجاج": "4.0 $",
        "شاورما لحم": "5.0 $",
        "بطاطا مقلية": "2.0 $",
        "وجبة شاورما دجاج (مع بطاطا ومشروب)": "6.5 $",
        "وجبة شاورما لحم (مع بطاطا ومشروب)": "7.0 $",
        "برغر لحم": "4.5 $",
        "برغر دجاج": "4.0 $",
        "مشروبات غازية": "1.0 $"
    }

    for item, price in menu.items():
        st.markdown(f"<div class='menu-box'><b>{item}</b> — <span class='price'>{price}</span></div>", unsafe_allow_html=True)

with col2:
    st.subheader("📍 معلومات التواصل والموقع")
    st.markdown(f"""
    <div class='contact-box'>
        <p><b>📞 واتساب:</b> <a href='https://wa.me/096464747' target='_blank' class='button'>096464747</a></p>
        <p><b>📍 العنوان:</b> شارع الملك فيصل، وسط المدينة</p>
        <p><b>⏰ ساعات العمل:</b> من 10 صباحًا إلى 12 منتصف الليل</p>
        <p><b>💳 العملات المقبولة:</b> الدولار الأمريكي ($)</p>
        <p><b>🚚 خدمة التوصيل متوفرة</b></p>
    </div>
    """, unsafe_allow_html=True)

# التذييل
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align:center;color:{gray};'>© 2025 Shawrma King | جميع الحقوق محفوظة</p>", unsafe_allow_html=True)
