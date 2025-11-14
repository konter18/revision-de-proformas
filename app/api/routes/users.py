# app/api/routes/users.py
from fastapi import APIRouter, Depends, HTTPException, Query, status
from typing import Annotated, List, Optional
from sqlmodel import Session, select
from sqlalchemy import or_, func

from app.models.user import User
from app.schema.user_schema import UserCreate, UserPublic, UserUpdate
from app.api.deps import get_session, get_current_active_user
from app.utils.password import hash_password

router = APIRouter(prefix="/users", tags=["Users"])

# -------------------------- Me --------------------------

@router.get("/me", response_model=UserPublic)
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)]
):
    return current_user

# ----------------------- Create -------------------------

@router.post("/", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(
    *,
    session: Session = Depends(get_session),
    user: UserCreate,
    current_user: User = Depends(get_current_active_user),
):
    # Solo superadmin crea usuarios
    if current_user.role != "superadmin":
        raise HTTPException(status_code=403, detail="No autorizado para crear usuarios")

    # Username único (case-insensitive)
    exists = session.exec(
        select(User).where(func.lower(User.username) == user.username.lower())
    ).first()
    if exists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El nombre de usuario ya está registrado",
        )

    new_user = User.model_validate(
        user, update={"hashed_password": hash_password(user.password)}
    )
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

# ------------------------ Read (list) --------------------

@router.get("/", response_model=List[UserPublic])
def read_users(
    *,
    session: Session = Depends(get_session),
    offset: int = 0,
    limit: int = Query(default=100, le=1000),
    exclude_me: bool = Query(False, description="Si true, no incluye al usuario actual"),
    current_user: User = Depends(get_current_active_user),
):
    if current_user.role == "superadmin":
        q = select(User)
        if exclude_me:
            q = q.where(User.id != current_user.id)
        users = session.exec(q.offset(offset).limit(limit)).all()
        return users

    # role == "user": solo se lista a sí mismo
    return [current_user] if not exclude_me else []

# ------------------------ Search -------------------------

@router.get("/search/", response_model=List[UserPublic])
def search_users(
    *,
    session: Session = Depends(get_session),
    query: str = Query(..., min_length=2),
    limit: int = Query(default=100, le=1000),
    current_user: User = Depends(get_current_active_user),
):
    term = f"%{query.strip()}%"

    if current_user.role == "superadmin":
        q = select(User).where(
            or_(
                User.username.ilike(term),
                User.first_name.ilike(term),
                User.last_name.ilike(term),
                User.role.ilike(term),
            )
        ).limit(limit)
        return session.exec(q).all()

    # role == "user": solo puede “buscarse” a sí mismo
    if (
        current_user.username.lower().find(query.strip().lower()) != -1
        or (current_user.first_name and current_user.first_name.lower().find(query.strip().lower()) != -1)
        or (current_user.last_name and current_user.last_name.lower().find(query.strip().lower()) != -1)
    ):
        return [current_user]
    return []

# ------------------------ Read one -----------------------

@router.get("/{user_id}", response_model=UserPublic)
def read_one_user(
    *,
    session: Session = Depends(get_session),
    user_id: int,
    current_user: User = Depends(get_current_active_user),
):
    user = session.get(User, user_id)
    if not user:
        # Evita ResponseValidationError devolviendo un 404 explícito
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    if current_user.role == "superadmin":
        return user

    # role == "user": sólo puede ver su propio perfil
    if user.id != current_user.id:
        raise HTTPException(status_code=403, detail="No autorizado")
    return user

# ------------------------ Update -------------------------

@router.patch("/{user_id}", response_model=UserPublic)
def update_user(
    *,
    session: Session = Depends(get_session),
    user_id: int,
    user: UserUpdate,
    current_user: User = Depends(get_current_active_user),
):
    if current_user.role != "superadmin":
        raise HTTPException(status_code=403, detail="No autorizado")

    db_user = session.get(User, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    data = user.model_dump(exclude_unset=True)

    if "password" in data:
        db_user.hashed_password = hash_password(data["password"])
        del data["password"]

    db_user.sqlmodel_update(data)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

# ---------------------- Deactivate -----------------------

@router.patch("/deactivate/{user_id}")
def deactivate_user(
    *,
    session: Session = Depends(get_session),
    user_id: int,
    current_user: User = Depends(get_current_active_user),
):
    if current_user.role != "superadmin":
        raise HTTPException(status_code=403, detail="No autorizado")

    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    user.is_active = False
    session.add(user)
    session.commit()
    return {"ok": True, "message": "Usuario desactivado"}
