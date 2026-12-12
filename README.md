# portfolio-api

Django REST API behind the portfolio site (`anel-graph.netlify.app`).

## Endpoints

| Method | Path | Notes |
| --- | --- | --- |
| GET | `/api/health/` | `200 {"status":"ok","database":"ok"}` or `503` if the database is unreachable. Used by the frontend to wake the free instance. |
| GET | `/api/profile/` | Single profile. `404` until one exists. |
| GET | `/api/projects/` | Paginated `{count,next,previous,results}`. Filters: `?category=web_app\|api\|tool`, `?featured=true`, `?search=` |
| GET | `/api/projects/{id}/` | One published project. |
| GET | `/api/skills/` · `/api/experience/` | Paginated lists. |
| POST | `/api/contact/` | `{name, email, message}` (message ≥ 10 chars). |
| POST | `/api/auth/login/` | `{username, password}` → `{token}` |
| `*` | `/api/admin/...` | Staff-only CMS (token auth). |

## Local development

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # set SECRET_KEY; leave DATABASE_URL empty for SQLite
python manage.py migrate
python manage.py seed_portfolio       # fills an empty database with the site content
python manage.py createsuperuser      # for /django-admin/ and the dashboard login
python manage.py runserver
```

## Tests

```bash
SECRET_KEY=test python manage.py test
```

## Deploy (Render)

| Setting | Value |
| --- | --- |
| Build command | `./build.sh` (installs, collects static, **migrates**, seeds only if the DB is empty) |
| Start command | `gunicorn portfolio_api.wsgi --log-file -` |
| Health check path | `/api/health/` |

Environment variables (see `.env.example`): `SECRET_KEY`, `DATABASE_URL`,
`CORS_ALLOWED_ORIGINS` (must include the Netlify origin, no trailing slash),
optionally `ALLOWED_HOSTS`, `DATABASE_SSL_REQUIRE`, `CSRF_TRUSTED_ORIGINS`, `LOG_LEVEL`.
The service's own `*.onrender.com` hostname is allowed automatically.

### Quick diagnosis

```bash
API=https://portfolio-api-x81w.onrender.com
curl -i  $API/api/health/                                   # first call can take ~50 s (cold start)
curl -si $API/api/projects/ -H 'Origin: https://anel-graph.netlify.app' | head -20
```

| Symptom | Cause | Fix |
| --- | --- | --- |
| `400 Bad Request` / DisallowedHost in logs | host not allowed | fixed by `RENDER_EXTERNAL_HOSTNAME`; or set `ALLOWED_HOSTS` |
| `200` but **no** `access-control-allow-origin` header | origin not in CORS list | set `CORS_ALLOWED_ORIGINS` |
| `503 {"database":"unavailable"}` | database paused/expired/wrong URL | restore/recreate DB, fix `DATABASE_URL`, redeploy |
| `200` with `"count": 0` | database empty/new | `python manage.py seed_portfolio` (or redeploy: `build.sh` seeds an empty DB) |
| `500` | see traceback in logs (now printed to stdout) | |


## Contact-form email

`POST /api/contact/` always stores the message (visible in the dashboard inbox) and then, if
configured, emails you a copy with *Reply-To* set to the visitor. It is rate-limited to 5 per hour
per IP. Email goes through [Resend](https://resend.com)'s HTTPS API, because free Render services
block SMTP. Set on Render: `RESEND_API_KEY` and `CONTACT_TO_EMAIL`. Optional `CONTACT_FROM_EMAIL`
(default `Portfolio <onboarding@resend.dev>`, which can only deliver to the address you signed up to
Resend with; verify your own domain to send from it). If unset, messages are still stored.

## Dashboard login without a shell

Free Render services have no Shell. Set `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL` and
`DJANGO_SUPERUSER_PASSWORD` in Render and redeploy: `build.sh` creates the user (no-op if it exists).
Log in at `/login` on the site, then delete the password variable. The login must be `is_staff`;
`createsuperuser` sets that.
