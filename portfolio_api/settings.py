import sys
from pathlib import Path
from decouple import config
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent


def env_list(name, default=''):
    """
    Read a comma-separated env var into a clean list.
    Strips whitespace, drops empty items and trailing slashes so that
    'https://site.app/, ' can never silently break CORS / hosts matching.
    """
    raw = config(name, default=default)
    return [item.strip().rstrip('/') for item in raw.split(',') if item.strip()]


SECRET_KEY = config('SECRET_KEY')
DEBUG      = config('DEBUG', default=False, cast=bool)

# ─── Hosts ────────────────────────────────────────────────────────────────────
# Render injects RENDER_EXTERNAL_HOSTNAME (e.g. portfolio-api-x81w.onrender.com)
# on every web service, so the service's own hostname is always allowed even
# if ALLOWED_HOSTS was never set. Without it every request is a 400 DisallowedHost.
ALLOWED_HOSTS = env_list('ALLOWED_HOSTS', default='localhost,127.0.0.1')
RENDER_EXTERNAL_HOSTNAME = config('RENDER_EXTERNAL_HOSTNAME', default='')
if RENDER_EXTERNAL_HOSTNAME and RENDER_EXTERNAL_HOSTNAME not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'corsheaders',
    'rest_framework',
    'rest_framework.authtoken',
    'portfolio',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'portfolio_api.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'portfolio_api.wsgi.application'

# ─── Database ─────────────────────────────────────────────────────────────────
# DATABASE_URL in production (Render / Supabase / Neon ...), SQLite locally.
# conn_health_checks drops a stale pooled connection instead of 500-ing on it
# (e.g. after the free instance slept or the database restarted).
DATABASE_URL = config('DATABASE_URL', default='')

if DATABASE_URL:
    DATABASES = {
        'default': dj_database_url.parse(
            DATABASE_URL,
            conn_max_age=600,
            conn_health_checks=True,
            ssl_require=config('DATABASE_SSL_REQUIRE', default=False, cast=bool),
        )
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }
    if not DEBUG:
        # On a free host the disk is wiped on every deploy/spin-down, so an
        # SQLite fallback in production silently serves an empty database.
        print(
            'WARNING: DATABASE_URL is not set - falling back to SQLite. '
            'Data will NOT persist on ephemeral hosting.',
            file=sys.stderr,
        )

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE     = 'Africa/Douala'
USE_I18N      = True
USE_TZ        = True

# ─── Static files ─────────────────────────────────────────────────────────────
# STATICFILES_STORAGE was removed in Django 5.1 and is silently ignored on
# Django 6 - STORAGES is the supported setting. The non-manifest WhiteNoise
# backend is used so a missing `collectstatic` degrades to unstyled admin
# pages rather than a 500.
STATIC_URL  = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage',
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ─── Security (behind Render's TLS-terminating proxy) ─────────────────────────
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SESSION_COOKIE_SECURE   = True
    CSRF_COOKIE_SECURE      = True

CSRF_TRUSTED_ORIGINS = env_list('CSRF_TRUSTED_ORIGINS')

# ─── DRF ──────────────────────────────────────────────────────────────────────
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    # Render sits behind one proxy; without this every visitor shares the proxy's IP.
    'NUM_PROXIES': 1,
    'DEFAULT_THROTTLE_RATES': {'contact': '5/hour'},
}

# ─── Contact-form email (Resend HTTPS API) ────────────────────────────────────
# Messages are always stored; these only control the email copy sent to you.
RESEND_API_KEY     = config('RESEND_API_KEY', default='')
CONTACT_TO_EMAIL   = config('CONTACT_TO_EMAIL', default='')
CONTACT_FROM_EMAIL = config('CONTACT_FROM_EMAIL', default='Portfolio <onboarding@resend.dev>')

# ─── CORS ─────────────────────────────────────────────────────────────────────
# The production frontend origin is allowed by default; override with the
# CORS_ALLOWED_ORIGINS env var (comma-separated, no trailing slashes) to add
# a custom domain. If this list is wrong, browsers silently block every API
# call and the site just looks empty.
CORS_ALLOWED_ORIGINS = env_list(
    'CORS_ALLOWED_ORIGINS',
    default='http://localhost:3000,http://127.0.0.1:3000,https://anel-graph.netlify.app,https://moiport.netlify.app',
)

CORS_ALLOW_CREDENTIALS = True

# ─── Logging ──────────────────────────────────────────────────────────────────
# With DEBUG=False Django only e-mails tracebacks to ADMINS (none configured),
# so 500s reached the logs as a bare status line with no cause. Send them to
# stdout so they show up in the Render log stream.
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'plain': {'format': '%(asctime)s %(levelname)s %(name)s: %(message)s'},
    },
    'handlers': {
        'console': {'class': 'logging.StreamHandler', 'formatter': 'plain'},
    },
    'root': {
        'handlers': ['console'],
        'level': config('LOG_LEVEL', default='INFO'),
    },
}
