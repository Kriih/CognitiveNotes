#!/usr/bin/env node
/**
 * Sincroniza 08 - Entendimientos/testimonios/*.html (solo lectura)
 * hacia wiki/src/content/docs/testimonios/*.md
 *
 * Uso: npm run sync:testimonios (desde wiki/)
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WIKI_DIR = path.resolve(__dirname, '..');
const REPO_DIR = path.resolve(WIKI_DIR, '..');
const SOURCE_DIR = path.join(REPO_DIR, '08 - Entendimientos', 'testimonios');
const TARGET_DIR = path.join(WIKI_DIR, 'src', 'content', 'docs', 'testimonios');

const FILE_MAP = [
	{ src: '00 - Inicio.html', dest: 'index.md', route: '/testimonios/', theme: 'tema-inicio' },
	{ src: '01 - Te.html', dest: 'te.md', route: '/testimonios/te/', theme: 'tema-te' },
	{ src: '02 - Ti.html', dest: 'ti.md', route: '/testimonios/ti/', theme: 'tema-ti' },
	{ src: '03 - Fe.html', dest: 'fe.md', route: '/testimonios/fe/', theme: 'tema-fe' },
	{ src: '04 - Fi.html', dest: 'fi.md', route: '/testimonios/fi/', theme: 'tema-fi' },
	{ src: '05 - Se.html', dest: 'se.md', route: '/testimonios/se/', theme: 'tema-se' },
	{ src: '06 - Si.html', dest: 'si.md', route: '/testimonios/si/', theme: 'tema-si' },
	{ src: '07 - Ne.html', dest: 'ne.md', route: '/testimonios/ne/', theme: 'tema-ne' },
	{ src: '08 - Ni.html', dest: 'ni.md', route: '/testimonios/ni/', theme: 'tema-ni' },
];

const CROSS_LINKS = [
	['../definiciones/00 - Inicio.html', '/definiciones/'],
	['../definiciones/01 - Te.html', '/definiciones/te/'],
	['../definiciones/02 - Ti.html', '/definiciones/ti/'],
	['../definiciones/03 - Fe.html', '/definiciones/fe/'],
	['../definiciones/04 - Fi.html', '/definiciones/fi/'],
	['../definiciones/05 - Se.html', '/definiciones/se/'],
	['../definiciones/06 - Si.html', '/definiciones/si/'],
	['../definiciones/07 - Ne.html', '/definiciones/ne/'],
	['../definiciones/08 - Ni.html', '/definiciones/ni/'],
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
	return html.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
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
	'relatos',
	'matices',
	'trucos',
	'familia-grid',
];

function addNotContentToBlocks(html) {
	return html.replace(/<(dl|div|ul|figure)\s+class="([^"]*)"/g, (full, tag, cls) => {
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
	const voidTags = new Set(['br', 'hr', 'img', 'input', 'meta', 'link', 'source']);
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

	const title = h1Match ? stripTags(h1Match[1]) : entry.src;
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

	parts.push(`<div class="cn-def-marker cn-tes-marker ${entry.theme}" aria-hidden="true"></div>`);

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
	if (indiceMatch) {
		const indiceWithClass = indiceMatch[0].replace('<nav class="indice"', '<nav class="indice not-content"');
		parts.push(compactHtmlBlock(indiceWithClass));
	}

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
	console.log(`Sincronizando testimonios desde: ${SOURCE_DIR}`);
	const written = FILE_MAP.map((entry) => {
		const destPath = convertFile(entry);
		return path.relative(WIKI_DIR, destPath);
	});
	console.log(`✔ ${written.length} páginas de testimonios sincronizadas:`);
	for (const file of written) {
		console.log(`  - ${file}`);
	}
}

main();
