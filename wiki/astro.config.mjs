// @ts-check
import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import starlight from '@astrojs/starlight';
import remarkAutolinkGlossary from './src/plugins/remark-autolink.mjs';

const EMPTY_ATTRS = { 'data-empty': 'true' };

export default defineConfig({
	site: 'https://cognitive-notes.web.app',
	markdown: {
		processor: unified({
			remarkPlugins: [remarkAutolinkGlossary],
		}),
	},
	integrations: [
		starlight({
			title: 'CognitiveNotes',
			description:
				'Wiki de estudio sobre tipología junguiana, funciones cognitivas y el sistema Objective Personality.',
			defaultLocale: 'root',
			locales: {
				root: {
					label: 'Español',
					lang: 'es',
				},
			},
			favicon: '/favicon.svg',
			customCss: [
				'./src/styles/editorial.css',
				'./src/styles/definiciones.css',
				'./src/styles/testimonios.css',
				'./src/styles/relaciones.css',
			],
			routeMiddleware: './src/routeData.ts',
			components: {
				ThemeProvider: './src/components/ThemeProvider.astro',
				ThemeSelect: './src/components/HeaderControls.astro',
				Header: './src/components/Header.astro',
			},
			head: [
				{
					tag: 'link',
					attrs: { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
				},
				{
					tag: 'link',
					attrs: {
						rel: 'preconnect',
						href: 'https://fonts.gstatic.com',
						crossorigin: '',
					},
				},
				{
					tag: 'link',
					attrs: {
						rel: 'stylesheet',
						href: 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&display=swap',
					},
				},
			],
			tableOfContents: false,
			sidebar: [
				{
					label: 'Definiciones',
					collapsed: true,
					items: [
						{ label: 'Ir a Definiciones →', slug: 'definiciones' },
					],
				},
				{
					label: 'Testimonios',
					collapsed: true,
					items: [
						{ label: 'Ir a Testimonios →', slug: 'testimonios' },
					],
				},
				{
					label: 'Relaciones',
					collapsed: true,
					items: [
						{ label: 'Inicio y matriz 16×16 →', slug: 'relaciones' },
						{ label: 'Atlas de moléculas →', slug: 'moleculas' },
					],
				},
				{
					label: 'Inicio',
					collapsed: true,
					items: [
						{ label: 'Por dónde empezar', slug: 'inicio/como-leer', attrs: EMPTY_ATTRS },
					],
				},
				{
					label: 'Las 8 Funciones',
					collapsed: true,
					items: [
						{ label: 'Visión general', slug: 'funciones', attrs: EMPTY_ATTRS },
						{ label: 'Te — Pensamiento extravertido', slug: 'funciones/te', attrs: EMPTY_ATTRS },
						{ label: 'Ti — Pensamiento introvertido', slug: 'funciones/ti', attrs: EMPTY_ATTRS },
						{ label: 'Fe — Sentimiento extravertido', slug: 'funciones/fe', attrs: EMPTY_ATTRS },
						{ label: 'Fi — Sentimiento introvertido', slug: 'funciones/fi', attrs: EMPTY_ATTRS },
						{ label: 'Se — Sensación extravertida', slug: 'funciones/se', attrs: EMPTY_ATTRS },
						{ label: 'Si — Sensación introvertida', slug: 'funciones/si', attrs: EMPTY_ATTRS },
						{ label: 'Ne — Intuición extravertida', slug: 'funciones/ne', attrs: EMPTY_ATTRS },
						{ label: 'Ni — Intuición introvertida', slug: 'funciones/ni', attrs: EMPTY_ATTRS },
					],
				},
				{
					label: 'Los 16 Tipos',
					collapsed: true,
					items: [
						{ label: 'Índice de los 16 tipos', slug: 'tipos', attrs: EMPTY_ATTRS },
					],
				},
				{
					label: 'Sistema OPS',
					collapsed: true,
					items: [
						{ label: 'Saviors, Demons y monedas', slug: 'ops', attrs: EMPTY_ATTRS },
						{ label: 'Animales (Sleep, Play, Consume, Blast)', slug: 'ops/animales', attrs: EMPTY_ATTRS },
						{ label: 'Modalidades sexuales y sensoriales', slug: 'ops/modalidades', attrs: EMPTY_ATTRS },
					],
				},
				{
					label: 'Libros y Tratado',
					collapsed: true,
					items: [
						{ label: 'Índice de libros', slug: 'libros', attrs: EMPTY_ATTRS },
						{ label: 'Libro+ (tratado integrador)', slug: 'libros/libro-plus', attrs: EMPTY_ATTRS },
					],
				},
				{
					label: 'Fuente Original de Jung',
					collapsed: true,
					items: [
						{ label: 'Tipos psicológicos (1921)', slug: 'jung', attrs: EMPTY_ATTRS },
					],
				},
				{
					label: 'Entrevistas y Casos',
					collapsed: true,
					items: [
						{ label: 'Entendimientos y entrevistas', slug: 'entrevistas', attrs: EMPTY_ATTRS },
					],
				},
			],
		}),
	],
});
