import streamlit as st
import sqlite3

st.title("📜 Travel History")

conn = sqlite3.connect(
    "travel.db"
)

cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM history ORDER BY id DESC"
)

rows = cursor.fetchall()

for row in rows:
    st.expander(
        f"Trip #{row[0]}"
    ).write(row[2])