// Amazon Associates tag provided by Walid on 2026-12-20.
// Tagged links ONLY for other authors' books. Walid's own books use direct
// untagged links (see books.ts). No affiliate links inside gift PDFs.
export const amazonAssociatesTag = 'barchanet07-20';

export const amazonSearch = (query: string) =>
  `https://www.amazon.com/s?k=${encodeURIComponent(query)}&tag=${amazonAssociatesTag}`;
