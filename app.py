import streamlit as st

st.title("Sistem Rekomendasi Laptop")

# Input user
budget = st.selectbox("Pilih Budget", ["rendah", "sedang", "tinggi"])
kebutuhan = st.selectbox("Kebutuhan", ["office", "programming", "desain", "gaming"])
portabilitas = st.selectbox("Portabilitas", ["ringan", "tidak penting"])
baterai = st.selectbox("Baterai", ["penting", "tidak"])
performa = st.selectbox("Performa", ["rendah", "sedang", "tinggi"])

# Rule-based system
rekomendasi = ""

if kebutuhan == "office" and budget == "rendah":
    rekomendasi = "Laptop entry-level (Celeron / Ryzen 3)"

elif kebutuhan == "programming" and performa == "sedang":
    rekomendasi = "Laptop dengan Intel i5 / Ryzen 5"

elif kebutuhan == "desain" and performa == "tinggi":
    rekomendasi = "Laptop dengan GPU (RTX/GTX)"

elif kebutuhan == "gaming" and budget == "tinggi":
    rekomendasi = "Laptop gaming (RTX series)"

elif portabilitas == "ringan" and baterai == "penting":
    rekomendasi = "Ultrabook tipis dan ringan"

else:
    rekomendasi = "Laptop standar sesuai kebutuhan umum"

# Output
if st.button("Tampilkan Rekomendasi"):
    st.success(f"Rekomendasi: {rekomendasi}")