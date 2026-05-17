# 🚀 Ultimate AI Image Verifier

<p align="center">

<img src="https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python" />
<img src="https://img.shields.io/badge/Streamlit-AI_App-red?style=for-the-badge&logo=streamlit" />
<img src="https://img.shields.io/badge/CLIP-OpenAI-black?style=for-the-badge" />
<img src="https://img.shields.io/badge/BLIP-Image_Captioning-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Status-Live-success?style=for-the-badge" />
<img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />

</p>

<p align="center">
  <b>AI-powered image verification system using CLIP + BLIP</b>
</p>

---

# 🌐 Live Demo

👉 **Try the Live App Here:**  
### 🔗 https://image-text-verifier.streamlit.app/

---

# 🌟 Features

✅ AI-generated image descriptions  
✅ Image-text similarity verification  
✅ Confidence score prediction  
✅ Human-like explanation system  
✅ Modern Streamlit interface  
✅ Lightweight and deployment-friendly  

---

# 🖼️ Demo Preview

![Demo Screenshot](screenshots/image01.jpg)

---

# 🧠 How It Works

## 1️⃣ Upload an Image

The user uploads an image through the Streamlit interface.

---

## 2️⃣ AI Caption Generation

BLIP automatically generates a natural language description for the image.

### Example

```text
a man in a blue shirt standing in front of a computer screen
```

---

## 3️⃣ Similarity Analysis

CLIP compares:

- uploaded image ↔ user description
- uploaded image ↔ AI-generated caption

to measure semantic similarity.

---

## 4️⃣ Final Verification

The system combines:

- similarity scores
- caption alignment
- contextual matching

to generate:

- ✅ Strong Match
- ⚠️ Partial Match
- ❌ Not Match

along with a confidence score and explanation.

---

# 📁 Project Structure

```text
image_text_verifier/
│
├── screenshots/
│   └── image01.jpg
│
├── .gitignore
├── README.md
├── requirements.txt
├── app.py
└── utils.py
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Ravish-sketch/image_text_verifier.git
cd image_text_verifier
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

Application will start locally at:

```text
http://localhost:8501
```

---

# 🧪 Example Usage

## Input Description

```text
a man standing in front of a computer screen
```

## Output

```text
✅ Strong Match
Confidence Score: 0.61
```

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend |
| Streamlit | Web UI |
| CLIP | Image-text similarity |
| BLIP | Image captioning |
| PyTorch | Deep learning framework |

---

# 🚀 Future Improvements

- Multi-image comparison
- Deepfake detection
- API deployment
- Scene understanding
- LLM-based explanations
- Mobile-friendly UI

---

# 💼 Use Cases

✅ AI content moderation  
✅ Fake listing verification  
✅ Image-description validation  
✅ E-commerce verification  
✅ AI portfolio projects  
✅ Research and experimentation  

---

# 👨‍💻 Author

Developed by Ravish 🚀

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.