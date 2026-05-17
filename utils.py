import torch
import clip
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

device = "cuda" if torch.cuda.is_available() else "cpu"

# -------- CLIP --------
clip_model, preprocess = clip.load("ViT-B/32", device=device)

# -------- BLIP --------
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
blip_model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
).to(device)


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

    caption = processor.decode(out[0], skip_special_tokens=True)

    return caption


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
        image_features = clip_model.encode_image(image)
        text_features = clip_model.encode_text(tokens)

        image_features /= image_features.norm(dim=-1, keepdim=True)
        text_features /= text_features.norm(dim=-1, keepdim=True)

        similarity = (image_features @ text_features.T).squeeze()

    return similarity.max().item()


# -------- FINAL DECISION --------
def final_decision(user_score, caption_score, user_text, caption):

    explanation = []

    user_text = user_text.lower()
    caption = caption.lower()

    # -------- TEXT MATCH BONUS --------
    text_match_bonus = 0.0

    if any(word in caption for word in user_text.split()):
        text_match_bonus = 0.15
        explanation.append("User description aligns with AI caption.")

    # -------- FINAL SCORE --------
    final_score = (
        user_score * 0.6 +
        caption_score * 0.4 +
        text_match_bonus
    )

    # -------- THRESHOLDS --------
    if final_score > 0.55:
        result = "✅ Strong Match"
    elif final_score > 0.35:
        result = "⚠️ Partial Match"
    else:
        result = "❌ Not Match"

    return result, round(final_score, 2), explanation