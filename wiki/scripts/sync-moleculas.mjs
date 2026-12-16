#!/usr/bin/env node
/**
 * Sincroniza 08 - Entendimientos/moleculas.html (solo lectura)
 * hacia wiki/src/content/docs/moleculas/index.md
 *
 * Uso: npm run sync:moleculas (desde wiki/)
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WIKI_DIR = path.resolve(__dirname, '..');
const REPO_DIR = path.resolve(WIKI_DIR, '..');
const SOURCE_FILE = path.join(REPO_DIR, '08 - Entendimientos', 'moleculas.html');
const TARGET_FILE = path.join(WIKI_DIR, 'src', 'content', 'docs', 'moleculas', 'index.md');

function compactHtmlBlock(html) {
	return html
		.split('\n')
		.map((line) => line.trim())
		.filter((line) => line.length > 0)
		.join('\n');
}

function main() {
	console.log(`Sincronizando atlas de moléculas desde: ${SOURCE_FILE}`);
	if (!fs.existsSync(SOURCE_FILE)) {
		throw new Error(`No se encontró ${SOURCE_FILE}`);
	}

	const rawHtml = fs.readFileSync(SOURCE_FILE, 'utf8');
	const defsMatch = rawHtml.match(/<svg aria-hidden="true"[^>]*>[\s\S]*?<\/svg>/i);
	const gridMatch = rawHtml.match(/<main class="grilla">([\s\S]*?)<\/main>/i);

	if (!defsMatch || !gridMatch) {
		throw new Error('Estructura inesperada en moleculas.html');
	}

	const parts = [
		[
			'---',
			'title: "Atlas de moléculas · 16 perfiles"',
			'description: "Representación visual en moléculas 3D de los dieciséis perfiles: tamaño proporcional al peso de cada función y colores por familia cognitiva."',
			'---',
		].join('\n'),
		'<div class="cn-def-marker cn-rel-marker cn-mol-marker grupo-inicio" aria-hidden="true"></div>',
		compactHtmlBlock(defsMatch[0]),
		compactHtmlBlock(
			`<div class="cn-def-intro not-content">
<p class="sobretitulo">Referencia visual · Los dieciséis perfiles</p>
<p class="lema">Cada molécula muestra las cuatro funciones conscientes de un perfil en dos ejes cruzados: el tamaño de cada esfera refleja su peso habitual (de la función de base arriba a la inferior abajo) y el color distingue Pensamiento, Sentimiento, Sensación e Intuición.</p>
</div>`
		),
		compactHtmlBlock(
			`<div class="mol-leyenda not-content">
<span><i class="mol-dot dot-t"></i> Pensamiento (Te / Ti)</span>
<span><i class="mol-dot dot-f"></i> Sentimiento (Fe / Fi)</span>
<span><i class="mol-dot dot-s"></i> Sensación (Se / Si)</span>
<span><i class="mol-dot dot-n"></i> Intuición (Ne / Ni)</span>
</div>`
		),
		compactHtmlBlock(`<div class="mol-grilla not-content">\n${gridMatch[1].trim()}\n</div>`),
		compactHtmlBlock(
			`<div class="cn-def-footer not-content">
<p>Estas mismas moléculas ilustran los pares y cadenas en <a href="/relaciones/">Relaciones entre personas</a>. Para repasar qué hace cada función por separado, ver <a href="/definiciones/">Definiciones</a>.</p>
</div>`
		),
	];

	fs.mkdirSync(path.dirname(TARGET_FILE), { recursive: true });
	fs.writeFileSync(TARGET_FILE, parts.join('\n\n') + '\n', 'utf8');
	console.log(`✔ Sincronizado: ${path.relative(WIKI_DIR, TARGET_FILE)}`);
}

main();
