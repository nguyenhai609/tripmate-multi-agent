from functools import lru_cache

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2AuthorizationCodeBearer

from config.setting_env import get_settings

settings = get_settings()
ISSUER = f"{settings.keycloak_url}/realms/{settings.realm_name}"

oauth2_schema = OAuth2AuthorizationCodeBearer(
    authorizationUrl=f"{ISSUER}/protocol/openid-connect/auth",
    tokenUrl=f"{ISSUER}/protocol/openid-connect/token",
    auto_error=False,
)


@lru_cache
def jwks_client() -> jwt.PyJWKClient:
    return jwt.PyJWKClient(f"{ISSUER}/protocol/openid-connect/certs", timeout=5)


# 1. Token có thật và còn hạn không?
def validate_token(token: str) -> dict:
    try:
        key = jwks_client().get_signing_key_from_jwt(token).key
        return jwt.decode(
            token,
            key,
            algorithms=["RS256"],
            audience=settings.keycloak_audience,
            issuer=ISSUER,
            options={"require": ["exp", "sub"]},
        )
    except jwt.PyJWKClientConnectionError:
        raise HTTPException(503, "Không kết nối được Keycloak.")
    except jwt.PyJWTError:
        raise HTTPException(401, "Token không hợp lệ hoặc đã hết hạn.")


# 2. Người dùng là ai?
def get_current_user(token: str | None = Depends(oauth2_schema)) -> dict:
    if not token:
        raise HTTPException(401, "Bạn chưa đăng nhập.")
    return validate_token(token)


# 3. Người đó có quyền không?
def require_role(role: str):
    def role_checker(user: dict = Depends(get_current_user)) -> dict:
        if role not in user.get("realm_access", {}).get("roles", []):
            raise HTTPException(403, f"Bạn cần quyền '{role}'.")
        return user

    return role_checker