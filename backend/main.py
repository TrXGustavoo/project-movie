from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

from database import engine, Base
import models

models.Base.metadata.create_all(bind=engine)

# Configuração do CORS para permitir que o app mobile acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Em produção restringimos isso, mas para dev liberamos tudo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "A API e o Mobile estão conversando!"}