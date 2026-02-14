import streamlit as st
import time
import requests
from streamlit_lottie import st_lottie

# Konfigurasi Halaman
st.set_page_config(page_title="Happy Valentine's Day!", page_icon="💖", layout="centered")

# Fungsi untuk memuat animasi Lottie
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()
    st.set_page_config

# Load aset visual
lottie_heart = load_lottieurl("https://lottie.host/80447387-d958-450a-994c-8f15d97033f6/9N64n0yY5o.json")
lottie_love_cat = load_lottieurl("https://lottie.host/64299b80-1a7f-44a6-9818-f02758f8447d/7S5Bf92K9S.json")

# --- HEADER ---
st.title("💖 Pesan Spesial Untuk Princess Bauuu💖")
if lottie_heart:
    st_lottie(lottie_heart, height=200, key="coding")
else:
    st.write("💕 Animasi sedang dimuat...")

# --- PESAN PEMBUKA ---
st.write("""
### WOII BOTT!
gw cuman mau ngomong kalo lu tuhh bauu jadi lu harus mandi minimal sehari 5 kali yaa.
""")

# --- INTERAKSI KREATIF ---
with st.expander("Klik di sini untuk melihat alasan kenapa luu kerenn..."):
    reasons = [
        "Senyummu mencerahkan hariku ☀️",
        "Kamu punya hati yang sangat baik ❤️",
        "Dunia jadi lebih indah karena ada kamu 🌍",
        "Setiap momen bersamamu adalah favoritku ✨"
    ]
    for reason in reasons:
        st.write(f"- {reason}")
        time.sleep(0.3)

# --- TOMBOL INTERAKTIF ---
st.markdown("---")
st.subheader("apakah keyya adalah budak mas ghoni?")

col1, col2 = st.columns(2)

with col1:
    if st.button("YA! 😍"):
        st.balloons()
        st.success("Yeay! Kamu membuat hari ini jadi yang terbaik! ❤️")
        st.confetti = True # Visual tambahan

with col2:
    if st.button("Tentu Saja Ya! ✨"):
        st.snow()
        st.info("Jawaban yang sangat tepat! 🌹")

# --- FOOTER ---
st.markdown("---")
st.caption("Dibuat dengan ❤️ menggunakan Python & Streamlit by : KING GHONI TAMPAN DAN MAPAN")