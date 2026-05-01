from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from database import engine
from routers import users, movies, reviews

# Importamos nossos módulos e o novo router
import models
from database import engine
from routers import users 

# Cria as tabelas no banco de dados se não existirem
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Filmes",
    description="Rede Social de Filmes e Avaliações",
    version="1.0.0"
)

# Configuração do CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Aqui nós "plugamos" o arquivo de rotas de usuários no app principal!
app.include_router(users.router)
app.include_router(movies.router)
app.include_router(reviews.router)

# Rota de saúde (Health Check) só para o frontend saber se a API está no ar
@app.get("/")
def read_root():
    return {"status": "A API e o Mobile estão conversando!"}