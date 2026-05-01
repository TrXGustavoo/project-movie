from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base
from pydantic import BaseModel, EmailStr
from typing import List, Optional

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    # Relacionamento: Um usuário pode ter várias avaliações
    reviews = relationship("Review", back_populates="owner")

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    movie_tmdb_id = Column(Integer, index=True, nullable=False) # ID do filme na API do TMDB
    rating = Column(Float, nullable=False) # Nota, ex: 4.5
    comment = Column(Text, nullable=True) # Resenha do filme
    user_id = Column(Integer, ForeignKey("users.id"))

    # Relacionamento reverso
    owner = relationship("User", back_populates="reviews")
class MovieSearchResult(BaseModel):
    id: int
    title: str
    overview: str
    poster_path: Optional[str]
    release_date: Optional[str]
    vote_average: float

class MovieSearchResponse(BaseModel):
    page: int
    results: List[MovieSearchResult]
    total_results: int
    total_pages: int