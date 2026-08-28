import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel
from app.schemas import WordDefinition, GrammarRule, QuizQuestion

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Erreur : GEMINI_API_KEY non trouvée dans le fichier .env")

client = genai.Client(api_key=api_key)


class GeminiAIOutput(BaseModel):
    vocabulary: list[WordDefinition]
    grammar: list[GrammarRule]
    quiz: list[QuizQuestion]


def analyze_text_with_gemini(text: str) -> GeminiAIOutput:
    prompt = (
        "Consignes strictes :\n"
        "1. Si le texte fourni est incompréhensible, du charabia ou non-chinois, renvoie des listes vides pour 'vocabulary', 'grammar' et 'quiz'.\n"
        "2. Tu es un professeur agrégé de mandarin pour étudiants francophones. Analyse ce texte de manière approfondie :\n"
        "   - VOCABULAIRE : Extrait TOUS les mots chinois individuels du texte (y compris les pronoms comme 我/你/他/她, les particules comme 的/了/着, les verbes, les noms, etc.) avec pinyin rigoureux (avec accents tonals) et traduction française concise. N'oublie AUCUN mot.\n"
        "   - GRAMMAIRE : Identifie au moins 4 à 8 points de grammaire structurants présents dans le texte (par exemple l'usage des particules 的/得/地/了/过/着, structures de temps, prépositions 在/从/对, compléments de direction/résultat, comparatifs, ordre SVO).\n"
        "     Pour chaque point, donne une explication claire et montre la structure exacte utilisée. Indique impérativement le niveau 'hsk_level' sous forme d'entier de 1 à 9 correspondant à la difficulté de la règle.\n"
        "   - QUIZ : Génère 3 à 5 questions à choix multiples pour valider la compréhension écrite et la maîtrise des structures du texte.\n\n"
        f"Texte à analyser :\n{text}"
    )

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=GeminiAIOutput,
            temperature=0.2,
        ),
    )

    return GeminiAIOutput.model_validate_json(response.text)