/**
 * Extrait un message d'erreur affichable depuis une erreur HTTP Angular.
 *
 * `err.error` peut prendre plusieurs formes selon le serveur et le type de
 * panne : objet JSON (`{ error: "..." }`), objet imbriqué, HTML brut (page
 * 404/500 servie par un reverse proxy) ou chaîne quelconque. Ce helper
 * n'affiche jamais "[object Object]" ni un flux HTML — il renvoie alors le
 * message de repli.
 */
export function apiErrorMessage(err: unknown, fallback: string): string {
  const body = (err as { error?: unknown })?.error;
  const objet = body && typeof body === 'object' ? (body as Record<string, unknown>) : null;
  const texte = (v: unknown): string | null =>
    typeof v === 'string' && v.trim().length > 0 && v.trim().length < 400 ? v.trim() : null;

  return (
    texte(objet?.['error']) ||
    texte(objet?.['message']) ||
    texte(body) ||
    fallback
  );
}
