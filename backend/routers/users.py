from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import SessionLocal

# O APIRouter funciona como um "mini FastAPI"
# O prefixo já garante que todas as rotas aqui comecem com /users
router = APIRouter(
    prefix="/users",
    tags=["Usuários"] # Isso organiza lindamente o seu Swagger UI
)

# Dependência do Banco de Dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1. CREATE: Cadastrar Usuário
@router.post("/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user_email = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user_email:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    
    db_user_username = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user_username:
        raise HTTPException(status_code=400, detail="Nome de usuário já está em uso")
    
    fake_hashed_password = user.password + "notreallyhashed"
    novo_usuario = models.User(username=user.username, email=user.email, hashed_password=fake_hashed_password)
    
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    return novo_usuario

# 2. READ: Listar todos os usuários (com paginação)
@router.get("/", response_model=List[schemas.UserResponse])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    usuarios = db.query(models.User).offset(skip).limit(limit).all()
    return usuarios

# 3. READ: Buscar um usuário específico pelo ID
@router.get("/{user_id}", response_model=schemas.UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    usuario = db.query(models.User).filter(models.User.id == user_id).first()
    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return usuario

# 4. DELETE: Excluir um usuário
@router.delete("/{user_id}", status_code=204) # 204 significa "Sucesso, sem conteúdo para retornar"
def delete_user(user_id: int, db: Session = Depends(get_db)):
    usuario = db.query(models.User).filter(models.User.id == user_id).first()
    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    db.delete(usuario)
    db.commit()
    return None