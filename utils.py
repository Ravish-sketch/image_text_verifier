import torch
import clip
import numpy as np
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
from ultralytics import YOLO

device = "cuda" if torch.cuda.is_available() else "cpu"

# -------- CLIP --------
clip_model, preprocess = clip.load("ViT-B/32", device=device)

# -------- BLIP --------
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
blip_model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
).to(device)

# -------- YOLO --------
yolo_model = YOLO("models/yolov8n.pt")


# -------- HELPERS --------
def _pil(file):
    file.seek(0)
    return Image.open(file).convert("RGB")


# -------- CAPTION --------
def generate_caption(image_file):
    image = _pil(image_file)
    inputs = processor(image, return_tensors="pt").to(device)

    out = blip_model.generate(
        **inputs,
        max_length=50,
        num_beams=5
    )

    return processor.decode(out[0], skip_special_tokens=True)


# -------- OBJECT DETECTION --------
def detect_objects(image_file):
    image = _pil(image_file)
    image_np = np.array(image)

    results = yolo_model(image_np)

    names = results[0].names
    detected = set()

    if results[0].boxes is not None:
        for box in results[0].boxes:
            detected.add(names[int(box.cls[0])])

    return list(detected)


# -------- SIMILARITY --------
def get_similarity(image_file, text):
    image = preprocess(_pil(image_file)).unsqueeze(0).to(device)

    prompts = [
        text,
        f"A photo of {text}",
        f"A realistic image of {text}",
        f"This image shows {text}",
    ]

    tokens = clip.tokenize(prompts).to(device)

    with torch.no_grad():
        img_f = clip_model.encode_image(image)
        txt_f = clip_model.encode_text(tokens)

        img_f /= img_f.norm(dim=-1, keepdim=True)
        txt_f /= txt_f.norm(dim=-1, keepdim=True)

        sim = (img_f @ txt_f.T).squeeze()

    return sim.max().item()


# -------- FINAL DECISION (FIXED LOGIC) --------
def final_decision(user_score, caption_score, detected_objects, user_text, caption):

    explanation = []

    user_text = user_text.lower()
    caption = caption.lower()

    # 🔥 TEXT MATCH BONUS (VERY IMPORTANT)
    text_match_bonus = 0.0
    if any(word in caption for word in user_text.split()):
        text_match_bonus = 0.15
        explanation.append("User description aligns with AI caption.")

    # 🔥 OBJECT BONUS (NOT STRICT)
    object_bonus = 0.0
    if "person" in detected_objects:
        if any(w in user_text for w in ["man", "person", "boy", "woman"]):
            object_bonus = 0.1
            explanation.append("Detected person matches description.")

    # 🔥 FINAL SCORE (BALANCED)
    final_score = (
        user_score * 0.5 +
        caption_score * 0.4 +
        text_match_bonus +
        object_bonus
    )

    # 🔥 RELAXED THRESHOLDS (REALISTIC)
    if final_score > 0.55:
        result = "✅ Strong Match"
    elif final_score > 0.35:
        result = "⚠️ Partial Match"
    else:
        result = "❌ Not Match"

    return result, round(final_score, 2), explanation