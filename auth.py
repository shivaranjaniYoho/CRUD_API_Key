
import os
from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("API_KEY")

# Read API key from request header
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


# Verify API key
def verify_api_key(api_key: str | None = Depends(api_key_header)):

    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="API Key is missing"
        )

    if api_key != API_KEY:
        raise HTTPException(
            status_code=403,
            detail="Invalid API Key"
        )

    return api_key
