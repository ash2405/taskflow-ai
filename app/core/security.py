from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import UUID, uuid4

import jwt
from pwdlib import PasswordHash

from app.core.expection import AppError
from app.core.config import setting

password_hasher = PasswordHash.recommended()


class AuthError(AppError):
    def __init__(self,message:str="nvalid or expired credentials") ->None:
        super().__init__(
            message=message,
            code="UNAUTHORIZED",
            status_code=401
        )

def hash_password(plain_password:str)->str:
    return password_hasher.hash(plain_password)

def verify_password(hashed_password:str,plain_password:str)->bool:
    return password_hasher.verify(plain_password,hashed_password)

def _create_token(
        *,
        ids:UUID,
        token_type:str,
        expire_delta:timedelta,
        extra_claims: dict[str,Any] | None = None
)-> tuple[str,str,datetime]:
    now = datetime.now(timezone.utc())
    expires_at = now + expire_delta
    jti = str(uuid4())

    payload: dict[str, Any] = {
        "sub": str(ids),
        "jti": jti,
        "type": token_type,
        "iat": int(now.timestamp()),
        "exp": int(expires_at.timestamp()),
    }

    if extra_claims:
        payload.update(extra_claims)

    encoded = jwt.encode(payload, setting.jwt_secret_key, algorithm=setting.jwt_algorithm)
    return encoded, jti, expires_at

def create_access_token(
        user_id:UUID,
        *,
        tenant_id:UUID | None = None,
        role:str | None = None
):
    extra = dict[str,Any] = {}
    if tenant_id is not None:
        extra["tenant_id"] = str(tenant_id)

    if role is not None:
        extra["role"] = role

    token,_,_= _create_token(
        ids=user_id,
        token_type="access",
        expire_delta=timedelta(minutes=setting.access_token_expire_minutes),
        extra_claims=extra

    )

    return token

def create_refresh_token(
        user_id:UUID,
)-> tuple[str, str, datetime]:
   return _create_token(
            ids=user_id,
            token_type="refresh",
            expire_delta=timedelta(minutes=setting.refresh_token_expire_days)
    
        )
    

def decode_token(
        token:str,
        *,
        expected_type:str | None = None
)-> dict[str,Any]:
    try:
        payload = jwt.decode(
            token,
            setting.jwt_secret_key,
            algorithms=[setting.jwt_algorithm]
        )

    except jwt.ExpiredSignatureError as exce:
        raise AuthError("Token has expired") from exce
    
    except jwt.InvalidTokenError as exce:
        raise AuthError("Invalid Token") from exce
    
    token_type = payload.get("type")

    if expected_type and token_type != expected_type:
        raise AuthError(f"Expected {expected_type} token")
    
    if not payload.get("sub"):
        raise AuthError("Token missing subject")

    return payload