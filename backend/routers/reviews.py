from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import SessionLocal

router = APIRouter(
    prefix="/reviews",
    tags=["Avaliações"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Rota para CRIAR uma avaliação
@router.post("/", response_model=schemas.ReviewResponse)
def create_review(review: schemas.ReviewCreate, db: Session = Depends(get_db)):
    # 1. Verifica se o usuário que está dando a nota realmente existe
    user = db.query(models.User).filter(models.User.id == review.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    # 2. Validação de regra de negócio: a nota deve ser de 0 a 5
    if review.rating < 0 or review.rating > 5:
        raise HTTPException(status_code=400, detail="A nota deve ser entre 0 e 5")

    # 3. Salva no banco
    nova_avaliacao = models.Review(
        movie_tmdb_id=review.movie_tmdb_id,
        rating=review.rating,
        comment=review.comment,
        user_id=review.user_id
    )
    
    db.add(nova_avaliacao)
    db.commit()
    db.refresh(nova_avaliacao)
    return nova_avaliacao

# Rota para LER as avaliações de um filme específico
@router.get("/movie/{movie_tmdb_id}", response_model=List[schemas.ReviewResponse])
def get_movie_reviews(movie_tmdb_id: int, db: Session = Depends(get_db)):
    reviews = db.query(models.Review).filter(models.Review.movie_tmdb_id == movie_tmdb_id).all()
    return reviews