import streamlit as st
import pandas as pd
import cv2
import tempfile
import os

from vision_inference import extract_features_from_video
from sensor_processing import process_sensor_csv
from reasoning_engine import run_reasoner, load_ontology, save_instance_to_ontology

# Load ontology once
onto = load_ontology("fall_ontology.owl")

st.title("Fall Detection Web App")

tab1, tab2 = st.tabs(["📹 Vision Input", "📈 Sensor Input"])

with tab1:
    st.header("YOLO-Based Fall Detection from Video")
    uploaded_video = st.file_uploader("Upload a short video clip (MP4)", type=["mp4", "avi"])

    if uploaded_video is not None:
        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(uploaded_video.read())
        tfile_path = tfile.name

        st.video(tfile_path)
        st.write("Processing video...")
        vision_data = extract_features_from_video(tfile_path)

        st.success("Vision features extracted.")
        st.dataframe(vision_data)

        for _, row in vision_data.iterrows():
            save_instance_to_ontology(
                onto, row.to_dict(), instance_prefix="VisionFrame"
            )

with tab2:
    st.header("Accelerometer CSV Processing")
    uploaded_csv = st.file_uploader("Upload accelerometer CSV (columns: ax, ay, az)", type="csv")

    if uploaded_csv is not None:
        df = pd.read_csv(uploaded_csv)
        st.write("First few rows of sensor data:")
        st.dataframe(df.head())

        events = process_sensor_csv(df)
        for event in events:
            save_instance_to_ontology(
                onto, event, instance_prefix="SensorEvent"
            )
        st.success(f"{len(events)} sensor-based fall events added to ontology.")

# Run reasoning
if st.button("🧠 Run Ontology Reasoner"):
    with st.spinner("Inferring fall events..."):
        results = run_reasoner(onto)
        if results:
            st.subheader("⚠️ Detected Falls:")
            for r in results:
                st.markdown(f"- **{r.name}** → {r.__class__}")
        else:
            st.success("✅ No confirmed fall detected.")
