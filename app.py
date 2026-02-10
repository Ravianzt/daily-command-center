import streamlit as st

PASSWORD = "1741"

st.set_page_config(page_title="Daily Command Center")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🔒 Protected App")
    pwd = st.text_input("Masukkan Password", type="password")

    if st.button("Login"):
        if pwd == PASSWORD:
            st.session_state.authenticated = True
            st.experimental_rerun()
        else:
            st.error("Password salah")

    st.stop()
import streamlit as st
import pandas as pd
from datetime import date
import os

st.set_page_config(page_title="Daily Command Center")

st.title("Daily Command Center")
st.caption("Health • Wealth • Wisdom")

FILE = "log.csv"

# ======================
# LOAD DATA
# ======================
if os.path.exists(FILE):
    df = pd.read_csv(FILE)
else:
    df = pd.DataFrame(columns=["date", "activity", "note"])

# ======================
# INPUT FORM
# ======================
st.subheader("Input Data Harian")

with st.form("daily_form"):
    input_date = st.date_input("Tanggal", date.today())
    activity = st.text_input("Aktivitas")
    note = st.text_area("Catatan")

    submitted = st.form_submit_button("Save")

    if submitted:
        new_row = {
            "date": input_date,
            "activity": activity,
            "note": note
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(FILE, index=False)
        st.success("Data berhasil disimpan!")

# ======================
# DELETE SECTION
# ======================
st.subheader("Hapus Data")

if not df.empty:
    selected_index = st.selectbox(
        "Pilih data yang mau dihapus",
        df.index,
        format_func=lambda x: f"{df.loc[x,'date']} - {df.loc[x,'activity']}"
    )

    if st.button("Delete"):
        df = df.drop(selected_index).reset_index(drop=True)
        df.to_csv(FILE, index=False)
        st.warning("Data berhasil dihapus!")
        st.experimental_rerun()
else:
    st.info("Belum ada data")

# ======================
# DISPLAY DATA
# ======================
st.subheader("Log Harian")
st.dataframe(df)