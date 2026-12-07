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
