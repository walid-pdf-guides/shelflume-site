// Walid Farhani's own books, provided by Walid on 2026-12-20.
// Direct untagged Amazon links, labelled as ours wherever they appear.
// Associates tagged links are only for other authors' books (tag not yet provided).
export interface OwnBook {
  title: string;
  series?: string;
  category: string;
  audience: string;
  blurb: string;
  guide: string; // Shelflume article slug
  cover?: string;
  links: { label: string; href: string }[];
}

export const ownBookCatalog: OwnBook[] = [
  {
    title: 'Secrets Beneath Hollow Creek',
    series: 'Hollow Creek · Book 1',
    category: 'Romantic Suspense',
    audience: 'Adult readers',
    blurb: 'Bookseller June Callahan comes home to sell her grandmother\u2019s bookshop and finds a cedar box of unsent letters. Sheriff Cole Bennett has carried the night Emma Hart vanished for eleven years.',
    guide: '/guides/secrets-beneath-hollow-creek',
    cover: '/images/covers/secrets-beneath-hollow-creek.jpg',
    links: [
      { label: 'Kindle (US)', href: 'https://www.amazon.com/dp/B0HTKDX65X' },
      { label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HTF9WZ8M' },
      { label: 'Kindle (UK)', href: 'https://www.amazon.co.uk/dp/B0HTKDX65X' },
      { label: 'Paperback (UK)', href: 'https://www.amazon.co.uk/dp/B0HTF9WZ8M' },
      { label: 'Kindle (DE)', href: 'https://www.amazon.de/dp/B0HTKDX65X' },
      { label: 'Paperback (DE)', href: 'https://www.amazon.de/dp/B0HTF9WZ8M' },
      { label: 'Kindle (FR)', href: 'https://www.amazon.fr/dp/B0HTKDX65X' },
      { label: 'Paperback (FR)', href: 'https://www.amazon.fr/dp/B0HTF9WZ8M' },
      { label: 'Kindle (ES)', href: 'https://www.amazon.es/dp/B0HTKDX65X' },
      { label: 'Paperback (ES)', href: 'https://www.amazon.es/dp/B0HTF9WZ8M' }
    ]
  },
  {
    title: 'Firelight and Lies',
    series: 'Hollow Creek · Book 2',
    category: 'Romantic Suspense',
    audience: 'Adult readers',
    blurb: 'Fire Captain Ethan Bennett and single mother Hannah Cole face a copycat arsonist — and the unexplained fire of 2015.',
    guide: '/guides/firelight-and-lies-hollow-creek',
    cover: '/images/covers/firelight-and-lies.jpg',
    links: [
      { label: 'Kindle (US)', href: 'https://www.amazon.com/dp/B0HW31N55F' },
      { label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HW8MF4HN' }
    ]
  },
  {
    title: 'Kissed by a Suspect',
    series: 'Hollow Creek · Book 3 · Coming soon',
    category: 'Romantic Suspense',
    audience: 'Adult readers',
    blurb: 'Baker Clara Nguyen gives an alibi, a job and her trust to Daniel Doyle, the prime suspect the whole town has already convicted.',
    guide: '/guides/kissed-by-a-suspect-hollow-creek',
    links: []
  },
  {
    title: "The Innkeeper's Secret",
    series: 'Hollow Creek · Book 4 · Coming soon',
    category: 'Romantic Suspense',
    audience: 'Adult readers',
    blurb: 'Innkeeper Grace Holloway and Deputy Sam Reyes investigate a guest who checked in under a dead girl\u2019s name.',
    guide: '/guides/the-innkeepers-secret-hollow-creek',
    links: []
  },
  {
    title: 'What the Creek Took',
    series: 'Hollow Creek · Book 5 · Coming soon',
    category: 'Romantic Suspense',
    audience: 'Adult readers',
    blurb: 'June and Cole\u2019s wedding — and the final truth about the night Emma Hart disappeared.',
    guide: '/guides/what-the-creek-took-hollow-creek',
    links: []
  },
  {
    title: 'Begin Again in Blue Cedar Falls',
    series: 'Love in Blue Cedar Falls · Book 1',
    category: 'Small-Town Romance',
    audience: 'Adult readers',
    blurb: 'A grumpy contractor meets a relentlessly optimistic bookstore owner in a Colorado mountain town built on second chances.',
    guide: '/guides/love-in-blue-cedar-falls-series',
    cover: '/images/covers/begin-again-blue-cedar-falls.jpg',
    links: [
      { label: 'Kindle (US)', href: 'https://www.amazon.com/dp/B0FG9DS14Y' },
      { label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0FYXDZBHY' }
    ]
  },
  {
    title: 'Feel Again in Blue Cedar Falls',
    series: 'Love in Blue Cedar Falls · Book 2',
    category: 'Small-Town Romance',
    audience: 'Adult readers',
    blurb: 'Chicago lawyer Grace Barnett never forgot the sad-eyed firefighter who vanished two years ago. Fire Chief Liam Callahan, widowed single dad, never expected her to walk into his town — or his pancake breakfast.',
    guide: '/guides/love-in-blue-cedar-falls-series',
    cover: '/images/covers/feel-again-blue-cedar-falls.png',
    links: [{ label: 'Kindle (US)', href: 'https://www.amazon.com/dp/B0FYS1ZNX8' }]
  },
  {
    title: 'Home Again in Blue Cedar Falls',
    series: 'Love in Blue Cedar Falls · Book 3',
    category: 'Small-Town Romance',
    audience: 'Adult readers',
    blurb: 'Another standalone steamy romance with a guaranteed happily-ever-after in Blue Cedar Falls.',
    guide: '/guides/love-in-blue-cedar-falls-series',
    cover: '/images/covers/home-again-blue-cedar-falls.png',
    links: [
      { label: 'Kindle (US)', href: 'https://www.amazon.com/dp/B0GC5GYVYD' },
      { label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0GCBYS4QQ' }
    ]
  },
  {
    title: 'Breathe Again in Blue Cedar Falls',
    series: 'Love in Blue Cedar Falls · Book 4 · Coming soon',
    category: 'Small-Town Romance',
    audience: 'Adult readers',
    blurb: 'The next standalone small-town romance in Blue Cedar Falls, Colorado — coming soon.',
    guide: '/guides/love-in-blue-cedar-falls-series',
    links: []
  },
  {
    title: 'Aethelgard: The Lumina Bearer',
    series: 'The Aetherian Chronicles · Book 1',
    category: 'YA Dystopian Fantasy',
    audience: 'Young adult readers',
    blurb: 'Seventeen-year-old scavenger Elara unearths a Lumina Shard and becomes the hunted Lumina Bearer in a world scarred by cataclysm.',
    guide: '/guides/aethelgard-aetherian-chronicles-series',
    cover: '/images/covers/aethelgard-lumina-bearer.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0H4RNKXZ4' }]
  },
  {
    title: 'Aethelgard: Shadow of the Nexus',
    series: 'The Aetherian Chronicles · Book 2',
    category: 'YA Dystopian Fantasy',
    audience: 'Young adult readers',
    blurb: 'Elara, Kaelen and a redeemed Valerius Thorne sail to the Shattered Isles to confront Malakor and the Void Walkers.',
    guide: '/guides/aethelgard-aetherian-chronicles-series',
    cover: '/images/covers/aethelgard-shadow-nexus.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0H4YY2K6F' }]
  },
  {
    title: 'Aethelgard: The Legacy of the Stars',
    series: 'The Aetherian Chronicles · Book 3',
    category: 'YA Dystopian Fantasy',
    audience: 'Young adult readers',
    blurb: 'Elara, now the Lumina Bridge, guides Kaelen, Finn, Lyra and Valerius against the Shadow Guardians in the trilogy finale.',
    guide: '/guides/aethelgard-aetherian-chronicles-series',
    cover: '/images/covers/aethelgard-legacy-stars.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0H6VLZPBN' }]
  },
  {
    title: 'Alif Baa Quest: Arabic Alphabet Workbook for Kids',
    series: 'Alif Baa Quest · Book 1',
    category: 'Bilingual & Arabic Learning',
    audience: 'Ages 4–8',
    blurb: 'Trace, write and color all 28 Arabic letters with letter forms, first words, numbers 1–20 and fun games. Fully voweled, with Latin pronunciation and English meanings.',
    guide: '/guides/alif-baa-quest-arabic-alphabet-workbook',
    cover: '/images/covers/alif-baa-quest-book1.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HV5GKMJ3' }]
  },
  {
    title: "Rayen's Dino Valley Adventures: The Lost Baby Triceratops",
    series: "Rayen's Dino Valley Adventures · Book 1",
    category: "Kids' Books",
    audience: 'Ages 4–8',
    blurb: 'A cozy bedtime dinosaur adventure with 3 real dinosaur facts, a find-the-friend activity and 6 Arabic words to learn.',
    guide: '/guides/rayens-dino-valley-lost-baby-triceratops',
    cover: '/images/covers/rayen-lost-baby-triceratops.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HV7QCZ1J' }]
  },
  {
    title: 'Zayna and the Lost Lighthouse',
    series: "Zayna's Seven Lights · Book 1",
    category: "Kids' Books",
    audience: 'Ages 4–8',
    blurb: 'The first of seven gentle lighthouse stories about kindness, courage and gratitude, ending with Arabic words to discover together.',
    guide: '/guides/zayna-and-the-lost-lighthouse',
    cover: '/images/covers/zayna-lost-lighthouse.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HV4QJZQL' }]
  },
  {
    title: 'Large Print Word Search for Seniors · Volume 1',
    series: 'Large Print Word Search for Seniors',
    category: 'Puzzles & Seniors',
    audience: 'Seniors and gift-givers',
    blurb: '100 easy large-print word search puzzles across 10 fun themes, words across or down only, with full solutions.',
    guide: '/guides/large-print-word-search-seniors',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HSL77V7J' }]
  },
  {
    title: 'Large Print Word Search for Seniors · Volume 2',
    series: 'Large Print Word Search for Seniors',
    category: 'Puzzles & Seniors',
    audience: 'Seniors and gift-givers',
    blurb: '100 new easy large-print puzzles: Bible & Faith, Christmas & Winter, Baking, Cars, Health, American Places and more.',
    guide: '/guides/large-print-word-search-seniors',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HSL71MS7' }]
  },
  {
    title: 'The Work Between Pings',
    category: 'Focus & Productivity',
    audience: 'Busy professionals and students',
    blurb: 'A practical, humane system for protecting your attention, building focus and doing meaningful work — with a thirty-day attention practice.',
    guide: '/guides/the-work-between-pings-focus-book',
    links: [{ label: 'Amazon (US)', href: 'https://www.amazon.com/dp/B0HH8NJ18J' }]
  },
  {
    title: 'Caregiver Daily Log Book: 66-Day Medical Tracker',
    category: 'Caregiving & Health Logs',
    audience: 'Family caregivers',
    blurb: 'A focused 66-day tracker for vitals, medications, meals, fluids, mood and doctor-visit preparation, in large 8.5×11 format.',
    guide: '/guides/caregiver-daily-log-book',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HF628YYD' }]
  },
  {
    title: 'Caregiver Health Log & Medical Tracker',
    category: 'Caregiving & Health Logs',
    audience: 'Family caregivers',
    blurb: 'The extended 300-page edition: daily vitals, medication schedules, meals, caregiver notes and doctor-visit pages for long-term care.',
    guide: '/guides/caregiver-health-log-medical-tracker',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HFMXYC4D' }]
  },
  {
    title: 'Composition Notebook: Wide Ruled, 200 Pages',
    category: 'School & Notebooks',
    audience: 'Students and teachers',
    blurb: 'Wide-ruled composition notebook with class schedule page, colored lines and quick-reference multiplication and conversion tables.',
    guide: '/guides/composition-notebook-wide-ruled',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0HF1BNMZL' }]
  }
,
  {
    title: 'Sage & Study: Weekly Student Planner',
    category: 'School & Notebooks',
    audience: 'High school, college and homeschool students',
    blurb: 'Undated weekly planner with assignment and exam trackers, reading log, habit tracker, vision board and bucket list in a soft floral design.',
    guide: '/guides/sage-and-study-weekly-student-planner',
    cover: '/images/covers/sage-and-study-planner.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0H8353NWN' }]
  }
,
  {
    title: 'Bloom & Study: Academic Planner for Students',
    category: 'School & Notebooks',
    audience: 'Teen students',
    blurb: 'Undated weekly and monthly planner with class schedule, habit and self-care tracker and weekly mood reflection in soft pastel floral design.',
    guide: '/guides/bloom-and-study-academic-planner',
    cover: '/images/covers/bloom-and-study-planner.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0H7C1DHMM' }]
  }
,
  {
    title: 'Focus & Flow: Daily Planner with Time Slots',
    category: 'Focus & Productivity',
    audience: 'Busy professionals and students',
    blurb: 'Undated daily planner with hourly schedule 6 AM-9 PM, top 3 priorities, to-do list, meal and water trackers and reflection notes.',
    guide: '/guides/focus-and-flow-daily-planner',
    cover: '/images/covers/focus-and-flow-planner.png',
    links: [{ label: 'Paperback (US)', href: 'https://www.amazon.com/dp/B0H73B5JXF' }]
  }
];

export const bookCategories = [...new Set(ownBookCatalog.map((b) => b.category))];
