# CognitiveNotes — Wiki (Astro + Starlight)

Sitio estático editorial de **CognitiveNotes**, hospedado en Firebase Hosting dentro del proyecto `crow-code`:

- **URL pública:** https://cognitive-notes.web.app

## Comandos principales

Desde la carpeta `wiki/`:

```bash
npm run sync     # Sincroniza Definiciones, Testimonios, Relaciones y Atlas de moléculas -> src/content/docs/
npm run dev      # Servidor local en http://localhost:4321
npm run build    # Genera el HTML estático e índice Pagefind en wiki/dist/
npm run preview  # Previsualiza el build compilado
```

Desde la raíz del repositorio (`CognitiveNotes/`):

```bash
npx -y firebase-tools@latest deploy --only hosting --project crow-code
```

## Estructura

- `src/content/docs/` — Páginas Markdown/MDX de la wiki (la portada curada está en `index.mdx`).
- `src/styles/editorial.css` — Tema editorial (papel cálido en modo claro, grafito cálido en modo oscuro).
- `src/plugins/glossary.mjs` — Mapa de términos para enlaces cruzados automáticos (8 funciones, 4 animales OPS, conceptos clave y 16 tipos).
- `src/plugins/remark-autolink.mjs` — Plugin Remark que enlaza la primera mención por documento evitando falsos positivos en español.
- `astro.config.mjs` — Configuración de idioma, fuentes, barra lateral y tabla de contenidos.
