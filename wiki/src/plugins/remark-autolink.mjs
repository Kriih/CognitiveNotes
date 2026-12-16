import { GLOSSARY } from './glossary.mjs';

const SKIP_TYPES = new Set([
	'link',
	'linkReference',
	'code',
	'inlineCode',
	'heading',
	'html',
	'definition',
	'yaml',
	'toml',
	'mdxJsxFlowElement',
	'mdxJsxTextElement',
	'mdxjsEsm',
	'mdxFlowExpression',
	'mdxTextExpression',
]);

// Contexto cognitivo que desambigua funciones al inicio de oración en español
const COGNITIVE_FOLLOW_RE =
	/^\s*(?:dominante|auxiliar|terciaria|inferior|sombra|masculin[ao]|femenin[ao]|Hero|Parent|Child|Inferior|Savior|Demon|vs\.?|\/|\)|—|-|·|y\s+(?:Te|Ti|Fe|Fi|Se|Si|Ne|Ni)|o\s+(?:Te|Ti|Fe|Fi|Se|Si|Ne|Ni))/;

const SENTENCE_START_RE = /(?:^|[.!?…:]\s+|—\s*)$/;

const escapeRegex = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

const glossaryMap = new Map(GLOSSARY.map((entry) => [entry.term, entry]));

// Ordenar términos más largos primero para evitar coincidencias parciales (p. ej. Saviors antes que Savior)
const sortedTerms = [...GLOSSARY]
	.sort((a, b) => b.term.length - a.term.length)
	.map((entry) => escapeRegex(entry.term));

const TERM_RE = new RegExp(`(?<![\\p{L}\\p{N}_])(${sortedTerms.join('|')})(?![\\p{L}\\p{N}_])`, 'gu');

function getCurrentRoute(file) {
	const filePath = file?.history?.[0] || file?.path || '';
	const normalized = filePath.replace(/\\/g, '/');
	const marker = '/src/content/docs/';
	const idx = normalized.indexOf(marker);
	if (idx === -1) return null;
	let rel = normalized.slice(idx + marker.length);
	rel = rel.replace(/\.(mdx?|markdown)$/i, '');
	if (rel === 'index') return '/';
	if (rel.endsWith('/index')) rel = rel.slice(0, -'/index'.length);
	return `/${rel}/`;
}

export default function remarkAutolinkGlossary() {
	return (tree, file) => {
		const currentRoute = getCurrentRoute(file);
		// No auto-enlazar la portada curada ni secciones con enlaces propios
		if (
			currentRoute === '/' ||
			currentRoute?.startsWith('/definiciones/') ||
			currentRoute?.startsWith('/testimonios/') ||
			currentRoute?.startsWith('/relaciones/') ||
			currentRoute?.startsWith('/moleculas/')
		)
			return;

		const linkedUrls = new Set();

		function processTextNode(node, isFirstChildOfBlock) {
			const text = node.value;
			if (!text) return null;

			TERM_RE.lastIndex = 0;
			let match;
			let lastIndex = 0;
			const parts = [];
			let changed = false;

			while ((match = TERM_RE.exec(text)) !== null) {
				const term = match[1];
				const entry = glossaryMap.get(term);
				if (!entry) continue;

				// No enlazar hacia la misma página ni repetir destino ya enlazado en el documento
				const targetPath = entry.url.split('#')[0];
				if (currentRoute && targetPath === currentRoute) continue;
				if (linkedUrls.has(entry.url)) continue;

				// Evitar falsos positivos en español al inicio de oración (p. ej. "Si alguien...", "Se observa...")
				if (entry.spanishAmbiguousStart) {
					const before = text.slice(0, match.index);
					const after = text.slice(match.index + term.length);
					const atStart =
						(isFirstChildOfBlock && before.trim().length === 0) ||
						(before.length > 0 && SENTENCE_START_RE.test(before));
					if (atStart && !COGNITIVE_FOLLOW_RE.test(after)) {
						continue;
					}
				}

				if (match.index > lastIndex) {
					parts.push({ type: 'text', value: text.slice(lastIndex, match.index) });
				}

				parts.push({
					type: 'link',
					url: entry.url,
					title: entry.title,
					data: {
						hProperties: {
							'data-autolink': 'true',
						},
					},
					children: [{ type: 'text', value: term }],
				});

				linkedUrls.add(entry.url);
				lastIndex = match.index + term.length;
				changed = true;
			}

			if (!changed) return null;

			if (lastIndex < text.length) {
				parts.push({ type: 'text', value: text.slice(lastIndex) });
			}
			return parts;
		}

		function walk(node) {
			if (!node || !Array.isArray(node.children)) return;
			if (SKIP_TYPES.has(node.type)) return;

			const nextChildren = [];
			for (let i = 0; i < node.children.length; i++) {
				const child = node.children[i];
				if (child.type === 'text') {
					const replaced = processTextNode(child, i === 0);
					if (replaced) {
						nextChildren.push(...replaced);
					} else {
						nextChildren.push(child);
					}
				} else {
					walk(child);
					nextChildren.push(child);
				}
			}
			node.children = nextChildren;
		}

		walk(tree);
	};
}
