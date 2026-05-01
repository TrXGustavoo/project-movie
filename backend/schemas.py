from pydantic import BaseModel, EmailStr
from typing import List, Optional

# Schema para receber os dados do frontend (App)
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

# Schema para devolver os dados (escondendo a senha)
class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True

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
    
class ReviewCreate(BaseModel):
    movie_tmdb_id: int
    rating: float
    comment: Optional[str] = None
    user_id: int # Por enquanto passamos manualmente para testar. No futuro, isso virá do Token de Login!

class ReviewResponse(BaseModel):
    id: int
    movie_tmdb_id: int
    rating: float
    comment: Optional[str]
    user_id: int

    class Config:
        from_attributes = True