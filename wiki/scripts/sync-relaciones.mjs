#!/usr/bin/env node
/**
 * Sincroniza 09 - Relaciones/*.html (solo lectura)
 * hacia wiki/src/content/docs/relaciones/*.md
 *
 * Uso: npm run sync:relaciones (desde wiki/)
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WIKI_DIR = path.resolve(__dirname, '..');
const REPO_DIR = path.resolve(WIKI_DIR, '..');
const SOURCE_DIR = path.join(REPO_DIR, '09 - Relaciones');
const TARGET_DIR = path.join(WIKI_DIR, 'src', 'content', 'docs', 'relaciones');

const FILE_MAP = [
	{ src: '00 - Inicio.html', dest: 'index.md', route: '/relaciones/', theme: 'grupo-inicio' },
	{ src: '01 - Dualidad.html', dest: 'dualidad.md', route: '/relaciones/dualidad/', theme: 'grupo-terreno' },
	{ src: '02 - Activacion.html', dest: 'activacion.md', route: '/relaciones/activacion/', theme: 'grupo-terreno' },
	{ src: '03 - Espejo.html', dest: 'espejo.md', route: '/relaciones/espejo/', theme: 'grupo-terreno' },
	{ src: '04 - Identidad.html', dest: 'identidad.md', route: '/relaciones/identidad/', theme: 'grupo-terreno' },
	{ src: '05 - Semi-dualidad.html', dest: 'semi-dualidad.md', route: '/relaciones/semi-dualidad/', theme: 'grupo-parcial' },
	{ src: '06 - Espejismo.html', dest: 'espejismo.md', route: '/relaciones/espejismo/', theme: 'grupo-parcial' },
	{ src: '07 - Cooperacion.html', dest: 'cooperacion.md', route: '/relaciones/cooperacion/', theme: 'grupo-parcial' },
	{ src: '08 - Afinidad.html', dest: 'afinidad.md', route: '/relaciones/afinidad/', theme: 'grupo-parcial' },
	{ src: '09 - Super-ego.html', dest: 'super-ego.md', route: '/relaciones/super-ego/', theme: 'grupo-contraste' },
	{ src: '10 - Extincion.html', dest: 'extincion.md', route: '/relaciones/extincion/', theme: 'grupo-contraste' },
	{ src: '11 - Cuasi-identidad.html', dest: 'cuasi-identidad.md', route: '/relaciones/cuasi-identidad/', theme: 'grupo-contraste' },
	{ src: '12 - Conflicto.html', dest: 'conflicto.md', route: '/relaciones/conflicto/', theme: 'grupo-contraste' },
	{ src: '13 - Beneficio.html', dest: 'beneficio.md', route: '/relaciones/beneficio/', theme: 'grupo-asimetrica' },
	{ src: '14 - Supervision.html', dest: 'supervision.md', route: '/relaciones/supervision/', theme: 'grupo-asimetrica' },
	{ src: '15 - Inversas y limites.html', dest: 'inversas-y-limites.md', route: '/relaciones/inversas-y-limites/', theme: 'grupo-inicio' },
];

const CROSS_LINKS = [
	['../08 - Entendimientos/definiciones/00 - Inicio.html', '/definiciones/'],
	['../08 - Entendimientos/definiciones/01 - Te.html', '/definiciones/te/'],
	['../08 - Entendimientos/definiciones/02 - Ti.html', '/definiciones/ti/'],
	['../08 - Entendimientos/definiciones/03 - Fe.html', '/definiciones/fe/'],
	['../08 - Entendimientos/definiciones/04 - Fi.html', '/definiciones/fi/'],
	['../08 - Entendimientos/definiciones/05 - Se.html', '/definiciones/se/'],
	['../08 - Entendimientos/definiciones/06 - Si.html', '/definiciones/si/'],
	['../08 - Entendimientos/definiciones/07 - Ne.html', '/definiciones/ne/'],
	['../08 - Entendimientos/definiciones/08 - Ni.html', '/definiciones/ni/'],
	['../08 - Entendimientos/testimonios/00 - Inicio.html', '/testimonios/'],
	['../08 - Entendimientos/testimonios/01 - Te.html', '/testimonios/te/'],
	['../08 - Entendimientos/testimonios/02 - Ti.html', '/testimonios/ti/'],
	['../08 - Entendimientos/testimonios/03 - Fe.html', '/testimonios/fe/'],
	['../08 - Entendimientos/testimonios/04 - Fi.html', '/testimonios/fi/'],
	['../08 - Entendimientos/testimonios/05 - Se.html', '/testimonios/se/'],
	['../08 - Entendimientos/testimonios/06 - Si.html', '/testimonios/si/'],
	['../08 - Entendimientos/testimonios/07 - Ne.html', '/testimonios/ne/'],
	['../08 - Entendimientos/testimonios/08 - Ni.html', '/testimonios/ni/'],
	['../08 - Entendimientos/moleculas.html', '/moleculas/'],
];

function escapeRe(str) {
	return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function encodeHrefPath(p) {
	return p.split('/').map((seg) => encodeURIComponent(seg)).join('/');
}

const LINK_REPLACEMENTS = [
	...CROSS_LINKS.flatMap(([rawPath, route]) => {
		const encoded = encodeHrefPath(rawPath);
		return [
			[new RegExp(`href="${escapeRe(encoded)}(#[^"]*)?"`, 'g'), `href="${route}$1"`],
			[new RegExp(`href="${escapeRe(rawPath)}(#[^"]*)?"`, 'g'), `href="${route}$1"`],
		];
	}),
	...FILE_MAP.flatMap(({ src, route }) => {
		const encoded = encodeURIComponent(src);
		return [
			[new RegExp(`href="${escapeRe(encoded)}(#[^"]*)?"`, 'g'), `href="${route}$1"`],
			[new RegExp(`href="${escapeRe(src)}(#[^"]*)?"`, 'g'), `href="${route}$1"`],
		];
	}),
];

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

function compactHtmlBlock(html) {
	return html
		.split('\n')
		.map((line) => line.trim())
		.filter((line) => line.length > 0)
		.join('\n');
}

const RICH_CLASSES = [
	'ficha',
	'bloque-destacado',
	'dibujo',
	'escena',
	'pautas',
	'pares-mol',
	'cadenas-mol',
	'pares-lista',
	'familia-grid',
	'matriz-envoltura',
	'leyenda-matriz',
	'tabla-envoltura',
	'dialogo',
	'ancho',
];

function addNotContentToBlocks(html) {
	return html.replace(/<(dl|div|figure|nav)\s+class="([^"]*)"/g, (full, tag, cls) => {
		if (cls.includes('not-content')) return full;
		const tokens = cls.split(/\s+/);
		if (tokens.some((t) => RICH_CLASSES.includes(t))) {
			return `<${tag} class="${cls} not-content"`;
		}
		return full;
	});
}

function splitTopLevelHtmlBlocks(html) {
	const blocks = [];
	const voidTags = new Set([
		'br', 'hr', 'img', 'input', 'meta', 'link', 'source',
		'path', 'line', 'rect', 'circle', 'ellipse', 'polygon', 'polyline', 'stop',
	]);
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

function convertSectionBody(sectionInnerHtml, sectionId) {
	const chunks = [];
	let rest = sectionInnerHtml.trim();

	if (sectionId) {
		chunks.push(`<span id="${sectionId}" class="cn-anchor" aria-hidden="true"></span>`);
	}

	const h2Match = rest.match(/^<h2[^>]*>([\s\S]*?)<\/h2>\s*/i);
	if (h2Match) {
		const h2Inner = h2Match[1].replace(/\s+/g, ' ').trim();
		const numMatch = h2Inner.match(/^<span class="num">([^<]+)<\/span>\s*([\s\S]*)$/);
		if (numMatch) {
			chunks.push(`## <span class="num">${numMatch[1]}.</span> ${numMatch[2]}`);
		} else {
			chunks.push(`## ${h2Inner}`);
		}
		rest = rest.slice(h2Match[0].length).trim();
	}

	const topLevelBlocks = splitTopLevelHtmlBlocks(rest);
	for (const block of topLevelBlocks) {
		const trimmed = block.trim();
		if (!trimmed) continue;

		const h3Match = trimmed.match(/^<h3[^>]*>([\s\S]*?)<\/h3>$/i);
		if (h3Match) {
			chunks.push(`### ${h3Match[1].replace(/\s+/g, ' ').trim()}`);
			continue;
		}

		chunks.push(compactHtmlBlock(addNotContentToBlocks(trimmed)));
	}

	return chunks.join('\n\n');
}

function convertFile(entry) {
	const srcPath = path.join(SOURCE_DIR, entry.src);
	if (!fs.existsSync(srcPath)) {
		throw new Error(`No se encontró el archivo fuente: ${srcPath}`);
	}

	const rawHtml = fs.readFileSync(srcPath, 'utf8');
	const html = rewriteLinks(rawHtml);

	const defsMatch = html.match(/<svg aria-hidden="true"[^>]*>[\s\S]*?<\/svg>/i);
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
	const indiceMatch = portadaHtml.match(/<nav class="indice"[\s\S]*?<\/nav>/i);

	let title = entry.src;
	let subtitleHtml = null;
	if (h1Match) {
		const h1Raw = h1Match[1];
		const subMatch = h1Raw.match(/<span class="subtitulo-h1">([\s\S]*?)<\/span>/i);
		if (subMatch) {
			subtitleHtml = subMatch[1].trim();
			title = stripTags(h1Raw.replace(subMatch[0], ''));
		} else {
			title = stripTags(h1Raw);
		}
	}
	const description = lemaMatch ? stripTags(lemaMatch[1]) : title;

	const parts = [];

	parts.push(
		[
			'---',
			`title: ${yamlQuote(title)}`,
			`description: ${yamlQuote(description)}`,
			'---',
		].join('\n')
	);

	// Marcador de sección + familia de relación
	parts.push(`<div class="cn-def-marker cn-rel-marker ${entry.theme}" aria-hidden="true"></div>`);

	// Gradientes 3D compartidos para moléculas SVG
	if (defsMatch) {
		parts.push(compactHtmlBlock(defsMatch[0]));
	}

	// Cabecera editorial (sobretítulo + subtítulo h1 + lema + ficha + índice)
	const introChunks = [];
	if (sobretituloMatch) {
		introChunks.push(`<p class="sobretitulo">${sobretituloMatch[1].trim()}</p>`);
	}
	if (subtitleHtml) {
		introChunks.push(`<p class="subtitulo-h1">${subtitleHtml}</p>`);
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
	if (indiceMatch) {
		const indiceWithClass = indiceMatch[0].replace('<nav class="indice"', '<nav class="indice not-content"');
		parts.push(compactHtmlBlock(indiceWithClass));
	}

	// Secciones principales de <main>
	const sectionRe = /<section(?:\s+id="([^"]+)")?[^>]*>([\s\S]*?)<\/section>/gi;
	let secMatch;
	while ((secMatch = sectionRe.exec(mainMatch[1])) !== null) {
		const converted = convertSectionBody(secMatch[2], secMatch[1]);
		if (converted) parts.push(converted);
	}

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
	console.log(`Sincronizando relaciones desde: ${SOURCE_DIR}`);
	const written = FILE_MAP.map((entry) => {
		const destPath = convertFile(entry);
		return path.relative(WIKI_DIR, destPath);
	});
	console.log(`✔ ${written.length} páginas de relaciones sincronizadas:`);
	for (const file of written) {
		console.log(`  - ${file}`);
	}
}

main();
