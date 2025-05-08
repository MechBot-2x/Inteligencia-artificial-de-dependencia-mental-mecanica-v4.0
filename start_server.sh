#!/bin/bash
source .venv/bin/activate
pg_ctl start -D $PREFIX/var/lib/postgresql
python manage.py runserver 0.0.0.0:8000
