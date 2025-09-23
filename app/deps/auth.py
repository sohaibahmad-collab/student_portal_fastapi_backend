from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.security import decode_access_token
# from app.controller import user as crud_user
from app.controller.user import UserService, get_user_service

# Tells FastAPI that tokens are expected in the "Authorization: Bearer <token>" header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme),service: UserService = Depends(get_user_service)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(token)  # decode JWT
        user_id = payload.get("sub")          # we stored user.id in "sub"
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # load user from DB
    user = await service.get_user(int(user_id))
    if user is None:
        raise credentials_exception
    return user
