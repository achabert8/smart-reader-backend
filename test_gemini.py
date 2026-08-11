import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

# 1. Charger la clé API depuis le fichier .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Erreur : GEMINI_API_KEY non trouvée dans le fichier .env")

# 2. Initialiser le client Gemini
client = genai.Client(api_key=api_key)

# 3. Définir le schéma JSON de sortie souhaité avec Pydantic
class WordDefinition(BaseModel):
    word: str
    pinyin: str
    translation: str

class GrammarRule(BaseModel):
    point: str
    explanation: str

class QuizQuestion(BaseModel):
    question: str
    options: list[str]
    answer: str

class TextAnalysisResponse(BaseModel):
    vocabulary: list[WordDefinition]
    grammar: list[GrammarRule]
    quiz: list[QuizQuestion]

# 4. Texte de test (Exemple en chinois)
sample_text = "我是上海大学的学生。我每天学习汉语，我觉得中文 dynamic 很有趣。"

# 5. Appeler l'API Gemini avec Structured Output
print("Envoi du texte à Gemini...")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=f"Analyse ce texte pédagogique et extrait le vocabulaire important, la grammaire et génère un quiz : {sample_text}",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=TextAnalysisResponse,
        temperature=0.2,
    ),
)

# 6. Afficher le résultat JSON brut envoyé par l'IA
print("\n--- Réponse de Gemini (JSON) ---")
print(response.text)