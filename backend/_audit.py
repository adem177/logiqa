import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PDFS = os.path.join(BASE, 'frontend', 'public', 'pdfs')
VIDS = os.path.join(BASE, 'frontend', 'public', 'videos')

# CHAPTER_MAP exact de backend/app.py
CHAPTER_MAP = {
    1: ('langage-c', 1), 2: ('langage-c', 2), 3: ('langage-c', 3),
    4: ('langage-c', 4), 5: ('langage-c', 5), 6: ('langage-c', 6),
    7: ('algebre', 1), 8: ('algebre', 2), 9: ('algebre', 3),
    10: ('algebre', 4), 11: ('algebre', 5), 12: ('algebre', 6),
    13: ('analyse', 1), 14: ('analyse', 2), 15: ('analyse', 3),
    16: ('analyse', 4), 17: ('analyse', 5), 18: ('analyse', 6),
    19: ('systemes-logiques', 1), 20: ('systemes-logiques', 2),
    21: ('systemes-logiques', 3), 22: ('systemes-logiques', 4),
    23: ('systemes-logiques', 5), 24: ('systemes-logiques', 6),
    25: ('algorithmes', 1), 26: ('algorithmes', 2), 27: ('algorithmes', 3),
    28: ('algorithmes', 4), 29: ('algorithmes', 5), 30: ('algorithmes', 6),
    31: ('base-de-donnees', 1), 32: ('base-de-donnees', 2), 33: ('base-de-donnees', 3),
    34: ('base-de-donnees', 4), 35: ('base-de-donnees', 5), 36: ('base-de-donnees', 6),
    37: ('reseaux', 1), 38: ('reseaux', 2), 39: ('reseaux', 3),
    40: ('reseaux', 4), 41: ('reseaux', 5), 42: ('reseaux', 6),
    43: ('systeme-exploitation', 1), 44: ('systeme-exploitation', 2),
    45: ('systeme-exploitation', 3), 46: ('systeme-exploitation', 4),
    47: ('systeme-exploitation', 5), 48: ('systeme-exploitation', 6),
}

TITRES = {
    'langage-c': 'Langage C', 'algebre': 'Algebre', 'analyse': 'Analyse',
    'systemes-logiques': 'Systemes logiques', 'algorithmes': 'Algorithmes',
    'base-de-donnees': 'Base de donnees', 'reseaux': 'Reseaux',
    'systeme-exploitation': 'Systeme exploitation',
}

dossiers_pdfs = set(os.listdir(PDFS)) if os.path.isdir(PDFS) else set()

# Ressources en base qui prennent priorite sur le fallback
ressources_db = {}
try:
    from db import get_connection
    c = get_connection()
    cur = c.cursor()
    cur.execute("SELECT chapitre_id, COUNT(*) n FROM chapitre_ressources GROUP BY chapitre_id")
    for r in cur.fetchall():
        ressources_db[r['chapitre_id']] = r['n']
    c.close()
except Exception as e:
    print("(!) base indisponible:", e)

print("=" * 78)
print("AUDIT FALLBACK STATIQUE — CHAPTER_MAP  vs  frontend/public/pdfs")
print("=" * 78)

par_slug = {}
for cid, (slug, num) in sorted(CHAPTER_MAP.items()):
    par_slug.setdefault(slug, []).append((cid, num))

generables, bloques = [], []

for slug, chapitres in par_slug.items():
    dossier_ok = slug in dossiers_pdfs
    print(f"\n[{TITRES.get(slug, slug)}]  slug='{slug}'  "
          f"dossier {'TROUVE' if dossier_ok else 'ABSENT'}")
    if not dossier_ok:
        proche = [d for d in sorted(dossiers_pdfs)
                  if slug.split('-')[0] in d.lower().replace(' ', '')]
        if proche:
            print(f"    -> dossier existant probablement voulu: {proche}")

    for cid, num in chapitres:
        d = os.path.join(PDFS, slug, f'chapitre{num}')
        pdfs = [f for f in os.listdir(d)] if os.path.isdir(d) else []
        nb_pdf = len([f for f in pdfs if f.lower().endswith('.pdf')])

        vd = os.path.join(VIDS, slug, f'chapitre{num}')
        nb_vid = len(os.listdir(vd)) if os.path.isdir(vd) else 0

        en_db = ressources_db.get(cid, 0)
        etat = "OK" if (nb_pdf or nb_vid) else "KO"
        detail = f"    ch.{cid:<2} n{num}  pdf={nb_pdf}  video={nb_vid}  ressources_db={en_db}  -> {etat}"
        if nb_pdf == 0 and nb_vid == 0 and en_db == 0:
            detail += "   (aucune source)"
        print(detail)

        (generables if etat == "OK" else bloques).append((cid, slug, num, en_db))

print("\n" + "=" * 78)
print(f"RESULTAT : {len(generables)}/48 chapitres avec source statique")
print(f"           {len(bloques)}/48 chapitres SANS aucune source")
print("=" * 78)

print("\n--- Chapitres sans aucune source (fallback + base) ---")
for cid, slug, num, en_db in bloques:
    print(f"  ch.{cid:<2} {slug} n{num}")

print("\n--- Dossiers presents sur disque mais NON references dans CHAPTER_MAP ---")
slugs_map = {s for s, _ in CHAPTER_MAP.values()}
for d in sorted(dossiers_pdfs):
    if d not in slugs_map:
        n = len([f for _, s, _, _ in generables + bloques if s == d])
        print(f"  '{d}'  (ignore par le code)")
