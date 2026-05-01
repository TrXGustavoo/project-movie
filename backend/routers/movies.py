from fastapi import APIRouter, HTTPException, Query
import requests
import os
from dotenv import load_dotenv
import schemas

# Carrega as variáveis do arquivo .env
load_dotenv()

router = APIRouter(
    prefix="/movies",
    tags=["Filmes"]
)

TMDB_API_KEY = os.getenv("TMDB_API_KEY")
TMDB_BASE_URL = "https://api.themoviedb.org/3"

@router.get("/search", response_model=schemas.MovieSearchResponse)
def search_movies(query: str = Query(..., description="Nome do filme para buscar")):
    if not TMDB_API_KEY:
        raise HTTPException(status_code=500, detail="Chave da API do TMDB não configurada.")

    # URL exata para buscar filmes no TMDB, já com o idioma em português
    url = f"{TMDB_BASE_URL}/search/movie?api_key={TMDB_API_KEY}&query={query}&language=pt-BR&page=1"
    
    # Fazendo a requisição (o Python fazendo o papel de navegador)
    response = requests.get(url)
    
    if response.status_code != 200:
         raise HTTPException(status_code=response.status_code, detail="Erro ao buscar dados no TMDB")
    
    return response.json()