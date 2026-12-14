import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Radio Sense Analyzer", layout="centered")
st.title("Radio Sense Analyzer")
st.write("RF Signal & Frequency Anomaly Checker")

freq_mhz = st.number_input("Frequency (MHz)", min_value=1.0, max_value=100000.0, value=2450.0, step=10.0)
signal_dbm = st.number_input("Signal Strength (dBm)", min_value=-150.0, max_value=20.0, value=-45.0, step=1.0)
notes = st.text_area("Observation / Sector notes", value="Unusual RF signal spike detected at 2.45 GHz in Sector 3", height=100)

if st.button("Analyze Signal"):
    st.caption(f"Checked at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    if signal_dbm > -30.0 or any(word in notes.lower() for word in ["spike", "jamming", "interference", "anomaly"]):
        st.warning("Signal Anomaly / High Power Spike Detected!")
        st.write(f"Frequency: **{freq_mhz} MHz** | Strength: **{signal_dbm} dBm**")
        if notes.strip():
            st.write("Notes:", notes.strip())
    else:
        st.success("Signal looks normal within expected range.")
        st.write(f"Frequency: **{freq_mhz} MHz** | Strength: **{signal_dbm} dBm**")
