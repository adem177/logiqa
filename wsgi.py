"""Entrypoint Vercel (runtime Python) pour l'API Flask Logiqa.

Vercel détecte ce fichier (wsgi.py à la racine) grâce au preset Flask issu de
requirements.txt et route toutes les requêtes vers la variable `app`.

backend/app.py utilise des imports de premier niveau (`from db import ...`,
`from init_db import ...`) : on ajoute donc backend/ au sys.path avant de
l'importer.
"""
import os
import sys

BACKEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend')
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

# Le système de fichiers de Vercel est en lecture seule (seul /tmp est
# inscriptible) : les uploads (vidéos) doivent être redirigés vers /tmp.
os.environ.setdefault('UPLOAD_ROOT', '/tmp/logiqa-public')

from app import app  # noqa: E402  (backend/app.py)

__all__ = ['app']
