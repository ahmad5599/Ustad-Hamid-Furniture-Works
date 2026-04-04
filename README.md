# Ustad Hamid Furniture Works Website

Astro-based multi-page website for Ustad Hamid Furniture Works (Est. 1984), focused on fast loading, clean structure, and strong local lead conversion.

## Tech Stack
- Astro (static site generator)
- Plain CSS (no UI framework)
- Component-based layout for easy maintenance

## Pages
- `/` Home
- `/about` About
- `/services` Services
- `/portfolio` Portfolio
- `/contact` Contact

## Project Structure

```text
.
├── public/
│   ├── images/
│   │   ├── clients/
│   │   ├── hero/
│   │   ├── logo/
│   │   ├── team/
│   │   └── portfolio/
│   │       ├── before-after/
│   │       ├── furniture/
│   │       ├── kitchens/
│   │       ├── offices/
│   │       └── wardrobes/
│   ├── favicon.ico
│   └── favicon.svg
├── src/
│   ├── components/
│   │   ├── Footer.astro
│   │   ├── Header.astro
│   │   ├── PortfolioGrid.astro
│   │   ├── ServiceCard.astro
│   │   ├── TestimonialCard.astro
│   │   └── WhatsAppButton.astro
│   ├── layouts/
│   │   └── BaseLayout.astro
│   ├── pages/
│   │   ├── about.astro
│   │   ├── contact.astro
│   │   ├── index.astro
│   │   ├── portfolio.astro
│   │   └── services.astro
│   └── styles/
│       └── global.css
├── astro.config.mjs
├── package.json
└── README.md
```

## Development

Install dependencies:

```bash
npm install
```

Run local dev server:

```bash
npm run dev
```

Create production build:

```bash
npm run build
```

Preview production build:

```bash
npm run preview
```

## Brand Tokens
- Primary dark: `#1E120A`
- Brand main: `#4A2C17`
- Secondary: `#8B5E3C`
- Accent / CTA: `#C9953A`
- Warm background: `#F2E8D5`
- Light background: `#FAF7F0`

## Image Placement Guide
- Hero images: `public/images/hero/`
- Logo assets: `public/images/logo/`
- Team photos: `public/images/team/`
- Client logos: `public/images/clients/`
- Portfolio photos by category: `public/images/portfolio/...`

## Notes
- Portfolio currently uses placeholders until real project photos are added.
- Contact form now opens WhatsApp with prefilled quote details for quick lead capture.
- LocalBusiness JSON-LD schema is included site-wide for local SEO.
- FAQPage JSON-LD schema is included on the contact page to support rich FAQ results.
- Google Business Profile is linked in site contact sections: https://share.google/tR33OX8kJfrBA62JG
- EN/UR language switch is available in the top navigation and remembers user preference.
- Full page-level bilingual content is implemented for Home, About, Services, Portfolio, and Contact.
- Added launch polish: custom 404 page, robots.txt, site.webmanifest, and richer OG/Twitter/canonical meta tags.

## Deployment
- Netlify config: netlify.toml
- Vercel config: vercel.json
- Full step-by-step guide: docs/deployment-guide.md

Both are configured to build Astro output from `dist` using `npm run build`.

## Release Check
Run one command before each deploy:

```bash
npm run release-check
```

## Launch Ops
- See docs/launch-checklist.md for:
	- Domain + SSL steps
	- Search Console sitemap submission
	- Google Business Profile sync
	- Final pre-launch QA tasks
