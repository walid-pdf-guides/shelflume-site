import { getCollection } from 'astro:content';

const pages = [
  '/', '/guides', '/kids-books', '/bilingual-books', '/novels', '/teacher-tools','/free-printables',
  '/book-matchmaker', '/our-books', '/authors', '/about', '/contact', '/privacy',
  '/affiliate-disclosure', '/editorial-policy'
];

export async function GET({ site }) {
  const base = site?.toString().replace(/\/$/, '') ?? 'https://shelflume-5d1.pages.dev';
  const guides = await getCollection('guides');
  const paths = [...pages, ...guides.map((g) => `/guides/${g.id}`)];
  const urls = paths.map((path) => `  <url><loc>${base}${path}</loc></url>`).join('\n');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>`, {
    headers: { 'Content-Type': 'application/xml' }
  });
}
