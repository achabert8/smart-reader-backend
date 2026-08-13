from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import AnalysisRequest, TextAnalysisResponse

# 1. Initialiser l'application FastAPI
app = FastAPI(
    title="Smart Reader Assistant API",
    description="API d'analyse de documents pédagogiques via Gemini",
    version="1.0.0"
)

# 2. Configurer le CORS (Cross-Origin Resource Sharing)
# Permet au futur Frontend (Flutter / Next.js) de communiquer avec l'API sans blocage navigateur
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En développement local, on autorise toutes les origines
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Route de test (Healthcheck)
@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API Smart Reader Assistant !"}

# 4. Première route POST pour l'analyse de texte
@app.post("/analyze-text")
def analyze_text(request: AnalysisRequest):
    # Pour aujourd'hui, on valide la réception du texte et on renvoie un retour temporaire (mock)
    return {
        "status": "success",
        "received_text": request.text,
        "message": "Endpoint prêt pour la connexion avec Gemini au Jour 4 !"
    }