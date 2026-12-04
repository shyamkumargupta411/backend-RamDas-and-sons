
"""Production settings for the PythonAnywhere deployment."""

from decouple import Csv

from .base import *  # noqa: F401,F403
from .base import config

DEBUG = False

SECRET_KEY = config("DJANGO_SECRET_KEY")
ALLOWED_HOSTS = config("DJANGO_ALLOWED_HOSTS", cast=Csv())

# PythonAnywhere / HTTPS configuration
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = config("SECURE_SSL_REDIRECT", default=True, cast=bool)

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

SECURE_HSTS_SECONDS = config(
    "SECURE_HSTS_SECONDS", default=31536000, cast=int
)
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

SECURE_REFERRER_POLICY = "same-origin"
X_FRAME_OPTIONS = "DENY"
SECURE_CONTENT_TYPE_NOSNIFF = True

# ---------------------------------------------------------------------------
# CORS / CSRF
# ---------------------------------------------------------------------------

# Allowed frontend origins:
# 1. Production Vercel frontend
# 2. Local Vite development frontend
# 3. Localhost alternative

CORS_ALLOWED_ORIGINS = [
    origin
    for origin in config(
        "CORS_ALLOWED_ORIGINS",
        default=(
            "https://frontend-ramdas-and-sons.vercel.app,"
            "http://localhost:5173,"
            "http://127.0.0.1:5173"
        ),
        cast=Csv(),
    )
    if origin
]

CORS_ALLOW_CREDENTIALS = False
CORS_ALLOW_ALL_ORIGINS = False

CSRF_TRUSTED_ORIGINS = [
    origin
    for origin in config(
        "CSRF_TRUSTED_ORIGINS",
        default=(
            "https://frontend-ramdas-and-sons.vercel.app,"
            "http://localhost:5173,"
            "http://127.0.0.1:5173"
        ),
        cast=Csv(),
    )
    if origin
]

# ---------------------------------------------------------------------------
# WhiteNoise static files
# ---------------------------------------------------------------------------

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}
