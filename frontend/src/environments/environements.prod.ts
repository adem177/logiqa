// En production, l'interface Angular et l'API Flask sont hébergées séparément
// (front + API sur Vercel, base TiDB Cloud).
export const environment = {
  production: true,
  apiUrl: 'https://logiqa-api.vercel.app'
};
