
from pathlib import Path
import streamlit as st
from ultralytics import YOLO
from PIL import Image

# ==============================
# Configuration
# ==============================

ROOT = Path(__file__).resolve().parents[3]

MODEL_PATH = (
    ROOT / "members/person_2_model_training/weights/best.pt"
)

st.set_page_config(
    page_title="Brain Tumor Detection",
    page_icon="🧠",
    layout="wide"
)

# ==============================
# Interface
# ==============================

st.title("🧠 Brain Tumor Detection")
st.subheader("YOLO11n - MRI Image Analysis")

st.write(
    "Upload an MRI image to detect and visualize "
    "the predicted tumor class."
)

@st.cache_resource
def load_model():
    return YOLO(str(MODEL_PATH))

if not MODEL_PATH.exists():
    st.error(f"Model not found: {MODEL_PATH}")
    st.stop()

model = load_model()

uploaded_file = st.file_uploader(
    "Choose an MRI image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original MRI")
        st.image(image, use_container_width=True)

    if st.button("Run Detection", type="primary"):

        with st.spinner("Analyzing MRI image..."):

            results = model.predict(
                source=image,
                conf=0.25,
                imgsz=640
            )

            result = results[0]

            annotated = result.plot()
            annotated = Image.fromarray(annotated[:, :, ::-1])

        with col2:
            st.subheader("Detection Result")
            st.image(annotated, use_container_width=True)

        st.subheader("Predictions")

        if result.boxes is not None and len(result.boxes) > 0:

            for box in result.boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])

                class_name = result.names[class_id]

                st.write(
                    f"**{class_name}** — "
                    f"Confidence: {confidence * 100:.2f}%"
                )

        else:
            st.info("No objects detected.")
