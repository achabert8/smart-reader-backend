import io
from fastapi.testclient import TestClient
from main import app
from app.nlp import segment_words, split_sentences

client = TestClient(app)

# --- 1. Tests unitaires NLP (Jieba & Regex) ---

def test_nlp_segmentation():
    text = "我是学生"
    tokens = segment_words(text)
    assert "我" in tokens
    assert "学生" in tokens

def test_nlp_sentence_splitting():
    text = "我是学生。你呢？"
    sentences = split_sentences(text)
    assert len(sentences) == 2
    assert sentences[0] == "我是学生。"
    assert sentences[1] == "你呢？"


# --- 2. Tests des routes API (Statuts et validations) ---

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Bienvenue sur l'API Smart Reader Assistant !"}

def test_analyze_text_too_short():
    response = client.post("/analyze-text", json={"text": "a"})
    assert response.status_code == 400
    assert "Le texte fourni doit contenir au moins 3 caractères." in response.json()["detail"]

def test_analyze_text_invalid_payload():
    # Envoi d'un mauvais type de données (int au lieu de str)
    response = client.post("/analyze-text", json={"text": 12345})
    assert response.status_code == 422

def test_analyze_file_invalid_extension():
    # Envoi d'un fichier .png non supporté
    file_content = b"fake image bytes"
    response = client.post(
        "/analyze-file",
        files={"file": ("image.png", io.BytesIO(file_content), "image/png")}
    )
    assert response.status_code == 400
    assert "Format de fichier non supporté" in response.json()["detail"]