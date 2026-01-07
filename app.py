import streamlit as st

st.set_page_config(page_title="Clinical Risk Signal Explorer")

st.title("🧠 Clinical Note Risk Signal Explorer")

note = st.text_area("Paste a clinical note")

if st.button("Analyze"):
    st.write("Characters:", len(note))
