"""Python Монгол лавлах — Django тохиргоо.

Бүх нууц болон орчноос хамаарах утгыг орчны хувьсагчаас (эсвэл backend/.env
файлаас) уншина. Жишээг .env.example-ээс үзнэ үү.
"""

import os
from pathlib import Path

import dj_database_url
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def env_bool(name: str, default: bool = False) -> bool:
    return os.environ.get(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def env_list(name: str, default: str = "") -> list[str]:
    return [item.strip() for item in os.environ.get(name, default).split(",") if item.strip()]


# Түлхүүр, нууц утга бүрийг ХААНААС авах, ХААНА тавихыг доорх тайлбарт бичсэн.
#   Render дээрх утгууд: render.yaml (Render → pydocs-api → Environment)
#   Локал утгууд:        backend/.env (backend/.env.example-ээс хуулна)

# Локал: .env-д true. Render: render.yaml автоматаар "false" тавина.
DEBUG = env_bool("DJANGO_DEBUG", False)

# Render: render.yaml-ийн generateValue-аар Render ӨӨРӨӨ үүсгэнэ — гараар оруулахгүй.
# Локал: python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
if not SECRET_KEY:
    if not DEBUG:
        raise RuntimeError("DJANGO_SECRET_KEY орчны хувьсагч тохируулаагүй байна.")
    SECRET_KEY = "dev-only-insecure-key"  # noqa: S105 — зөвхөн DEBUG горимд

# Render дээр тохируулах шаардлагагүй — доорх RENDER_EXTERNAL_HOSTNAME хаягийг автоматаар нэмнэ.
ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1")
# Хоосон үлдээнэ: сайт /api-г Next.js-ээр (next.config.ts) дамжуулдаг тул Vercel-ийн хаяг
# энд болон CORS-д хэрэггүй. Өөрийн домэйн холбовол л нэмнэ.
CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS", "")

# Render өөрийн хаягийг RENDER_EXTERNAL_HOSTNAME-д өгдөг (жишээ нь pydocs-api.onrender.com)
RENDER_HOST = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if RENDER_HOST:
    ALLOWED_HOSTS.append(RENDER_HOST)
    CSRF_TRUSTED_ORIGINS.append(f"https://{RENDER_HOST}")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "apps.content",
    "apps.glossary",
    "apps.search",
    "apps.feedback",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # админы CSS, JS-ийг Render дээр түгээнэ
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # templates/admin/login.html — шинэчилсэн нэвтрэх хуудас
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Өгөгдлийн сан:
#   DATABASE_URL байвал (Supabase, Render) түүнийг ашиглана — SSL заавал.
#   Байхгүй бол POSTGRES_* хувьсагчаар локал PostgreSQL руу холбогдоно.
# DATABASE_URL-ийг ХААНААС авах: Supabase → төсөл → дээд талын "Connect" → "Session pooler" →
#   URI-г хуулж, [YOUR-PASSWORD]-ийг төслийн нууц үгээр солино (Direct connection биш).
# ХААНА тавих: Render → pydocs-api → Environment → DATABASE_URL; локалд backend/.env.
if os.environ.get("DATABASE_URL"):
    DATABASES = {
        "default": dj_database_url.config(
            conn_max_age=60,
            conn_health_checks=True,
            ssl_require=env_bool("DATABASE_SSL_REQUIRE", True),
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.environ.get("POSTGRES_DB", "pydocs"),
            "USER": os.environ.get("POSTGRES_USER", "pydocs"),
            "PASSWORD": os.environ.get("POSTGRES_PASSWORD", ""),
            "HOST": os.environ.get("POSTGRES_HOST", "localhost"),
            "PORT": os.environ.get("POSTGRES_PORT", "5432"),
            "CONN_MAX_AGE": 60,
        }
    }

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "mn"
TIME_ZONE = "Asia/Ulaanbaatar"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]  # нэвтрэх хуудасны видео

# Next.js сайтын хаяг (Vercel). Админы "Сайтаас харах" болон нэвтрэх хуудасны холбоос.
# ХААНААС авах: Vercel → төсөл → Domains (жишээ нь https://pydocs-mn.vercel.app, төгсгөлд / үгүй).
# ХААНА тавих: Render → pydocs-api → Environment → FRONTEND_URL.
FRONTEND_URL = os.environ.get("FRONTEND_URL", "http://localhost:3000").rstrip("/")
# Үйлдвэрлэлд (DEBUG=false) шахсан, hash-тай статик файл; локал болон тестэд энгийн хадгалалт.
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"
        if DEBUG
        else "whitenoise.storage.CompressedManifestStaticFilesStorage"
    },
}

# REST API: зөвхөн JSON, нийтийн унших эрх; бичих эрх зөвхөн санал хүсэлтэд.
REST_FRAMEWORK = {
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "DEFAULT_PARSER_CLASSES": ["rest_framework.parsers.JSONParser"],
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
    "UNAUTHENTICATED_USER": None,
    "DEFAULT_THROTTLE_RATES": {"reports": "10/hour"},
}

# Жишээ код ажиллуулах хугацааны хязгаар (FR-07)
EXAMPLE_TIMEOUT_SECONDS = 5

# Үйлдвэрлэлийн орчинд HTTPS (NFR-02)
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = env_bool("DJANGO_SECURE_SSL_REDIRECT", True)
    SECURE_REDIRECT_EXEMPT = [r"^api/health$"]  # Render-ийн health check HTTP-ээр ирдэг
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 60 * 60 * 24 * 30
    SECURE_CONTENT_TYPE_NOSNIFF = True

# Алдааг Render-ийн "Logs" хэсэгт харуулна
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "WARNING"},
}
