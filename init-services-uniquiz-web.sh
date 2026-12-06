#!/bin/bash
set -e

python3 manage.py collectstatic --noinput

if [ "$IS_PRODUCTION" = "1" ]; then
    exec daphne -b 0.0.0.0 -p 8000 quiz.asgi:application
else
    exec python3 manage.py runserver 0.0.0.0:8000
fi