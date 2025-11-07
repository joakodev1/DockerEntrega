#!/bin/sh
set -e

if [ -n "$POSTGRES_HOST" ]; then
  echo "Esperando a la base de datos en $POSTGRES_HOST:$POSTGRES_PORT..."
  until python - <<'PY'
import os, socket
host = os.environ["POSTGRES_HOST"]
port = int(os.environ["POSTGRES_PORT"])
s = socket.socket()
try:
    s.connect((host, port))
    raise SystemExit(0)
except Exception:
    raise SystemExit(1)
finally:
    s.close()
PY
  do
    sleep 1
  done
  echo "Base de datos lista."
fi

echo "Aplicando migraciones..."
python manage.py migrate --noinput

echo "Colectando archivos estáticos..."
python manage.py collectstatic --noinput || true

if [ -n "$DJANGO_SUPERUSER_USERNAME" ]; then
  echo "Creando superusuario si no existe..."
  python manage.py shell <<'PY'
import os
from django.contrib.auth import get_user_model

User = get_user_model()
username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
email = os.environ.get("DJANGO_SUPERUSER_EMAIL")
password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")

if username and password and not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
PY
fi

echo "Levantando servidor Django..."
python manage.py runserver 0.0.0.0:8000
