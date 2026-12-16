#!/usr/bin/env node
/**
 * Sincroniza 08 - Entendimientos/definiciones/*.html (solo lectura)
 * hacia wiki/src/content/docs/definiciones/*.md
 *
 * Uso: npm run sync (desde wiki/)
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WIKI_DIR = path.resolve(__dirname, '..');
const REPO_DIR = path.resolve(WIKI_DIR, '..');
const SOURCE_DIR = path.join(REPO_DIR, '08 - Entendimientos', 'definiciones');
const TARGET_DIR = path.join(WIKI_DIR, 'src', 'content', 'docs', 'definiciones');

const FILE_MAP = [
	{ src: '00 - Inicio.html', dest: 'index.md', route: '/definiciones/', theme: 'tema-inicio' },
	{ src: '01 - Te.html', dest: 'te.md', route: '/definiciones/te/', theme: 'tema-te' },
	{ src: '02 - Ti.html', dest: 'ti.md', route: '/definiciones/ti/', theme: 'tema-ti' },
	{ src: '03 - Fe.html', dest: 'fe.md', route: '/definiciones/fe/', theme: 'tema-fe' },
	{ src: '04 - Fi.html', dest: 'fi.md', route: '/definiciones/fi/', theme: 'tema-fi' },
	{ src: '05 - Se.html', dest: 'se.md', route: '/definiciones/se/', theme: 'tema-se' },
	{ src: '06 - Si.html', dest: 'si.md', route: '/definiciones/si/', theme: 'tema-si' },
	{ src: '07 - Ne.html', dest: 'ne.md', route: '/definiciones/ne/', theme: 'tema-ne' },
	{ src: '08 - Ni.html', dest: 'ni.md', route: '/definiciones/ni/', theme: 'tema-ni' },
];

const LINK_REPLACEMENTS = FILE_MAP.flatMap(({ src, route }) => {
	const encoded = encodeURIComponent(src).replace(/%20/g, '%20');
	return [
		[new RegExp(`href="${escapeRe(encoded)}"`, 'g'), `href="${route}"`],
		[new RegExp(`href="${escapeRe(src)}"`, 'g'), `href="${route}"`],
	];
});

function escapeRe(str) {
	return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function stripTags(html) {
	return html
		.replace(/<[^>]+>/g, '')
		.replace(/\s+/g, ' ')
		.trim();
}

function yamlQuote(str) {
	return JSON.stringify(str);
}

function rewriteLinks(html) {
	let out = html;
	for (const [re, replacement] of LINK_REPLACEMENTS) {
		out = out.replace(re, replacement);
	}
	return out;
}

/**
 * Compacta un bloque HTML para que CommonMark lo parsee como un único bloque HTML
 * sin cortes por líneas en blanco ni bloques de código accidentales por indentación.
 */
function compactHtmlBlock(html) {
	return html
		.split('\n')
		.map((line) => line.trim())
		.filter((line) => line.length > 0)
		.join('\n');
}

/**
 * Añade la clase `not-content` a los bloques ricos para que los estilos propios
 * de definiciones no peleen con los márgenes genéricos de Starlight.
 */
function addNotContentToBlocks(html) {
	return html.replace(
		/<(dl|div|figure)\s+class="([^"]*)"/g,
		(full, tag, cls) => {
			if (cls.includes('not-content')) return full;
			const richClasses = [
				'ficha',
				'eje',
				'bloque-destacado',
				'matices',
				'dibujo',
				'escena',
				'quejas-grupo',
				'tabla-envoltura',
				'confusion',
				'desempate',
				'familia-grid',
			];
			const tokens = cls.split(/\s+/);
			if (tokens.some((t) => richClasses.includes(t))) {
				return `<${tag} class="${cls} not-content"`;
			}
			return full;
		}
	);
}

/**
 * Divide el interior de una <section> en elementos de primer nivel,
 * convirtiendo el <h2> principal en encabezado Markdown real para que
 * Starlight genere la tabla de contenidos (TOC) lateral automáticamente.
 */
function convertSectionBody(sectionInnerHtml, sectionId) {
	const chunks = [];
	let rest = sectionInnerHtml.trim();

	if (sectionId) {
		chunks.push(`<span id="${sectionId}" class="cn-anchor" aria-hidden="true"></span>`);
	}

	// 1. Extraer <h2> inicial de la sección
	const h2Match = rest.match(/^<h2[^>]*>([\s\S]*?)<\/h2>\s*/i);
	if (h2Match) {
		const h2Inner = h2Match[1].replace(/\s+/g, ' ').trim();
		// Separar el número de sección visual del texto para que el TOC quede limpio
		const numMatch = h2Inner.match(/^<span class="num">([^<]+)<\/span>\s*([\s\S]*)$/);
		if (numMatch) {
			chunks.push(`## <span class="num">${numMatch[1]}.</span> ${numMatch[2]}`);
		} else {
			chunks.push(`## ${h2Inner}`);
		}
		rest = rest.slice(h2Match[0].length).trim();
	}

	// 2. Recorrer elementos de primer nivel dentro de la sección
	//    (p, h3, ul, ol, div, figure) para mantener bloques limpios separados por líneas en blanco.
	const topLevelBlocks = splitTopLevelHtmlBlocks(rest);
	for (const block of topLevelBlocks) {
		const trimmed = block.trim();
		if (!trimmed) continue;

		// Si es un <h3> suelto de sección (como en 00 - Inicio: "Decidir · ...", "Percibir · ..."),
		// lo convertimos a ### Markdown para que aparezca en el TOC.
		const h3Match = trimmed.match(/^<h3[^>]*>([\s\S]*?)<\/h3>$/i);
		if (h3Match) {
			chunks.push(`### ${h3Match[1].replace(/\s+/g, ' ').trim()}`);
			continue;
		}

		chunks.push(compactHtmlBlock(addNotContentToBlocks(trimmed)));
	}

	return chunks.join('\n\n');
}

function splitTopLevelHtmlBlocks(html) {
	const blocks = [];
	const voidTags = new Set(['br', 'hr', 'img', 'input', 'meta', 'link', 'source', 'path', 'line', 'rect', 'circle', 'ellipse', 'polygon', 'polyline']);
	let i = 0;
	const len = html.length;

	while (i < len) {
		while (i < len && /\s/.test(html[i])) i++;
		if (i >= len) break;

		if (html.startsWith('<!--', i)) {
			const end = html.indexOf('-->', i + 4);
			if (end === -1) break;
			i = end + 3;
			continue;
		}

		if (html[i] !== '<') {
			const nextTag = html.indexOf('<', i);
			const end = nextTag === -1 ? len : nextTag;
			blocks.push(html.slice(i, end));
			i = end;
			continue;
		}

		const openMatch = html.slice(i).match(/^<([a-zA-Z0-9-]+)(?:\s[^>]*)?(\/?)>/);
		if (!openMatch) {
			blocks.push(html.slice(i));
			break;
		}

		const tagName = openMatch[1].toLowerCase();
		const selfClosing = openMatch[2] === '/' || voidTags.has(tagName);
		const start = i;
		i += openMatch[0].length;

		if (selfClosing) {
			blocks.push(html.slice(start, i));
			continue;
		}

		let depth = 1;
		const tagRe = new RegExp(`<(\/?)${tagName}(?:\\s[^>]*)?(\\/?)>`, 'gi');
		tagRe.lastIndex = i;
		let m;
		while ((m = tagRe.exec(html)) !== null) {
			if (m[1] === '/') {
				depth--;
			} else if (m[2] !== '/') {
				depth++;
			}
			if (depth === 0) {
				i = tagRe.lastIndex;
				break;
			}
		}

		blocks.push(html.slice(start, i));
	}

	return blocks;
}

function convertFile(entry) {
	const srcPath = path.join(SOURCE_DIR, entry.src);
	if (!fs.existsSync(srcPath)) {
		throw new Error(`No se encontró el archivo fuente: ${srcPath}`);
	}

	const rawHtml = fs.readFileSync(srcPath, 'utf8');
	const html = rewriteLinks(rawHtml);

	const portadaMatch = html.match(/<header class="portada[^"]*">([\s\S]*?)<\/header>/i);
	const mainMatch = html.match(/<main>([\s\S]*?)<\/main>/i);
	const footerMatch = html.match(/<footer[^>]*>([\s\S]*?)<\/footer>/i);

	if (!portadaMatch || !mainMatch) {
		throw new Error(`Estructura inesperada en ${entry.src}: falta <header class="portada"> o <main>`);
	}

	const portadaHtml = portadaMatch[1];
	const sobretituloMatch = portadaHtml.match(/<p class="sobretitulo">([\s\S]*?)<\/p>/i);
	const h1Match = portadaHtml.match(/<h1>([\s\S]*?)<\/h1>/i);
	const lemaMatch = portadaHtml.match(/<p class="lema">([\s\S]*?)<\/p>/i);
	const fichaMatch = portadaHtml.match(/<dl class="ficha">[\s\S]*?<\/dl>/i);
	const ejeMatch = portadaHtml.match(/<div class="eje"[\s\S]*?<\/div>\s*<\/div>\s*<p class="eje-pie">[\s\S]*?<\/p>\s*<\/div>/i);
	const indiceMatch = portadaHtml.match(/<nav class="indice"[\s\S]*?<\/nav>/i);

	const title = h1Match ? stripTags(h1Match[1]) : entry.src;
	const description = lemaMatch ? stripTags(lemaMatch[1]) : title;

	const parts = [];

	// Frontmatter de Starlight
	parts.push(
		[
			'---',
			`title: ${yamlQuote(title)}`,
			`description: ${yamlQuote(description)}`,
			'---',
		].join('\n')
	);

	// Marcador invisible que activa la paleta de acento/opuesta propia de la función
	parts.push(`<div class="cn-def-marker ${entry.theme}" aria-hidden="true"></div>`);

	// Cabecera editorial (sobretítulo + lema + ficha + barra 90/10)
	const introChunks = [];
	if (sobretituloMatch) {
		introChunks.push(`<p class="sobretitulo">${sobretituloMatch[1].trim()}</p>`);
	}
	if (lemaMatch) {
		introChunks.push(`<p class="lema">${lemaMatch[1].trim()}</p>`);
	}
	if (introChunks.length > 0) {
		parts.push(compactHtmlBlock(`<div class="cn-def-intro not-content">\n${introChunks.join('\n')}\n</div>`));
	}
	if (fichaMatch) {
		parts.push(compactHtmlBlock(addNotContentToBlocks(fichaMatch[0])));
	}
	if (ejeMatch) {
		parts.push(compactHtmlBlock(addNotContentToBlocks(ejeMatch[0])));
	}
	if (indiceMatch) {
		const indiceWithClass = indiceMatch[0].replace('<nav class="indice"', '<nav class="indice not-content"');
		parts.push(compactHtmlBlock(indiceWithClass));
	}

	// Secciones principales de <main> (excluye <nav class="paso"> porque Starlight ya provee paginación)
	const sectionRe = /<section(?:\s+id="([^"]+)")?[^>]*>([\s\S]*?)<\/section>/gi;
	let secMatch;
	while ((secMatch = sectionRe.exec(mainMatch[1])) !== null) {
		const converted = convertSectionBody(secMatch[2], secMatch[1]);
		if (converted) parts.push(converted);
	}

	// Nota de cierre del pie original
	if (footerMatch) {
		const footerText = footerMatch[1].trim();
		parts.push(compactHtmlBlock(`<div class="cn-def-footer not-content">\n${footerText}\n</div>`));
	}

	const output = parts.join('\n\n') + '\n';
	const destPath = path.join(TARGET_DIR, entry.dest);
	fs.mkdirSync(TARGET_DIR, { recursive: true });
	fs.writeFileSync(destPath, output, 'utf8');
	return destPath;
}

function main() {
	console.log(`Sincronizando definiciones desde: ${SOURCE_DIR}`);
	const written = FILE_MAP.map((entry) => {
		const destPath = convertFile(entry);
		return path.relative(WIKI_DIR, destPath);
	});
	console.log(`✔ ${written.length} páginas sincronizadas:`);
	for (const file of written) {
		console.log(`  - ${file}`);
	}
}

main();
