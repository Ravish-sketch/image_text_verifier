import streamlit as st
from utils import (
    get_similarity,
    generate_caption,
    detect_objects,
    final_decision
)
from PIL import Image

st.set_page_config(page_title="Ultimate AI Verifier", layout="centered")

st.title("🚀 Ultimate AI Image Verifier")
st.write("CLIP + BLIP + YOLO powered verification system")

uploaded_file = st.file_uploader("📷 Upload Image", type=["jpg", "png", "jpeg"])
text_input = st.text_input("✍️ Enter Description")

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width=400)

    # -------- AI Caption --------
    with st.spinner("Generating AI caption..."):
        caption = generate_caption(uploaded_file)

    st.subheader("🧠 AI Generated Description")
    st.write(caption)

    # -------- Object Detection --------
    with st.spinner("Detecting objects..."):
        objects = detect_objects(uploaded_file)

    st.subheader("🔎 Detected Objects")
    st.write(objects)

    # -------- Matching --------
    if text_input:
        with st.spinner("Analyzing..."):
            user_score = get_similarity(uploaded_file, text_input)
            caption_score = get_similarity(uploaded_file, caption)

            result, final_score, explanation = final_decision(
                user_score,
                caption_score,
                objects,
                text_input,
                caption
            )

        st.subheader("🎯 Final Result")
        st.write(result)
        st.write(f"Confidence Score: **{final_score:.2f}**")

        st.subheader("🧾 Explanation")
        for e in explanation:
            st.write(f"- {e}")