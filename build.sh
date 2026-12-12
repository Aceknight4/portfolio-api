#!/usr/bin/env bash
# Render build command:  ./build.sh
# Start command:         gunicorn portfolio_api.wsgi --log-file -
#
# Migrations run here (not at start-up) so a database problem fails the
# *deploy* loudly instead of leaving a "Live" service that 500s on every
# request. The seed step is --if-empty, so it only fills a brand-new / wiped
# database and never touches content you edited in the dashboard.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py seed_portfolio --if-empty

# One-off: set SEED_ADD_MISSING=true in Render, deploy once, then remove it. This adds
# any seed rows that are not in the database yet (for example a newly added project)
# and never changes rows that already exist, so dashboard edits are kept. It would also
# bring back a seeded row you deleted on purpose, which is why it is not on by default.
if [ "${SEED_ADD_MISSING:-}" = "true" ]; then
  python manage.py seed_portfolio
fi

# Optional: create the dashboard login without a shell (free Render services have none).
# Set DJANGO_SUPERUSER_USERNAME / DJANGO_SUPERUSER_EMAIL / DJANGO_SUPERUSER_PASSWORD in Render.
# Safe to leave in place: if the user already exists this is a harmless no-op.
if [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
  python manage.py createsuperuser --no-input || echo "Superuser already exists, skipping."
fi
