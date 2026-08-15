import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from app.schemas import TextAnalysisResponse

# Charger la clé API depuis le fichier .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Erreur : GEMINI_API_KEY non trouvée dans le fichier .env")

# Initialiser le client Gemini
client = genai.Client(api_key=api_key)

def analyze_text_with_gemini(text: str) -> TextAnalysisResponse:
    """
    Fonction qui envoie le texte à l'API Gemini et retourne
    un objet Pydantic structuré (vocabulaire, grammaire, quiz).
    """
    prompt = (
        f"Instructions strictes :"
        f"1. Si le texte fourni est incompréhensible, du charabia, ne contient pas de phrases cohérentes ni de chinois, renvoie des listes strictement vides pour 'vocabulary', 'grammar' et 'quiz'. "
        f"2. Sinon, tu es un assistant pédagogique expert. Analyse le texte suivant "
        f"et extrait le vocabulaire difficile avec pinyin/traduction, "
        f"les points de grammaire clés, et génère un quiz de compréhension :\n\n{text}"
    )

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TextAnalysisResponse,
            temperature=0.2,
        ),
    )

    # Gemini retourne un JSON correspondant exactement au schéma Pydantic TextAnalysisResponse
    # On reconstruit l'objet Pydantic à partir du texte JSON reçu
    return TextAnalysisResponse.model_validate_json(response.text)