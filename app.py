import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('model.joblib')

st.title("🎓 Prediksi Nilai TKA")
st.write("Atur nilai menggunakan slider")

# ======================
# INPUT DENGAN SLIDER
# ======================

jam_belajar = st.slider(
    "Jam belajar per hari",
    min_value=0,
    max_value=24,
    value=4,
    step=1
)

persen_kehadiran = st.slider(
    "Persentase kehadiran (%)",
    min_value=0,
    max_value=100,
    value=80,
    step=1
)

bimbel = st.selectbox(
    "Mengikuti bimbel?",
    ["ya", "tidak"]
)

# ======================
# PREDIKSI
# ======================
if st.button("Prediksi Nilai TKA"):
    data_baru = pd.DataFrame(
        [[jam_belajar, persen_kehadiran, bimbel]],
        columns=['jam_belajar_per_hari', 'persen_kehadiran', 'bimbel']
    )

    prediksi = model.predict(data_baru)

    # Pastikan prediksi minimal 0 dan maksimal 100
    prediksi_terbatas = max(0, min(float(prediksi[0]), 100))

    st.success(f"📊 Prediksi Nilai TKA: **{prediksi_terbatas:.0f}**")
