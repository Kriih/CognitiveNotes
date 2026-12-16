import { defineRouteMiddleware } from '@astrojs/starlight/route-data';

type NavItem = { label: string; href: string };

const DEFINICIONES_SEQUENCE: NavItem[] = [
	{ label: 'Guía introductoria', href: '/definiciones/' },
	{ label: '[Te] Resultados', href: '/definiciones/te/' },
	{ label: '[Ti] Coherencia', href: '/definiciones/ti/' },
	{ label: '[Fe] Grupo', href: '/definiciones/fe/' },
	{ label: '[Fi] Valor propio', href: '/definiciones/fi/' },
	{ label: '[Se] Presente', href: '/definiciones/se/' },
	{ label: '[Si] Lo probado', href: '/definiciones/si/' },
	{ label: '[Ne] Posibilidades', href: '/definiciones/ne/' },
	{ label: '[Ni] Un solo rumbo', href: '/definiciones/ni/' },
];

const TESTIMONIOS_SEQUENCE: NavItem[] = [
	{ label: 'Inicio de Testimonios', href: '/testimonios/' },
	{ label: '[Te] Resultados', href: '/testimonios/te/' },
	{ label: '[Ti] Coherencia', href: '/testimonios/ti/' },
	{ label: '[Fe] Grupo', href: '/testimonios/fe/' },
	{ label: '[Fi] Valor propio', href: '/testimonios/fi/' },
	{ label: '[Se] Presente', href: '/testimonios/se/' },
	{ label: '[Si] Lo probado', href: '/testimonios/si/' },
	{ label: '[Ne] Posibilidades', href: '/testimonios/ne/' },
	{ label: '[Ni] Un solo rumbo', href: '/testimonios/ni/' },
];

const RELACIONES_SEQUENCE: NavItem[] = [
	{ label: 'Inicio y matriz', href: '/relaciones/' },
	{ label: '01 · Dualidad', href: '/relaciones/dualidad/' },
	{ label: '02 · Activación', href: '/relaciones/activacion/' },
	{ label: '03 · Espejo', href: '/relaciones/espejo/' },
	{ label: '04 · Identidad', href: '/relaciones/identidad/' },
	{ label: '05 · Semi-dualidad', href: '/relaciones/semi-dualidad/' },
	{ label: '06 · Espejismo', href: '/relaciones/espejismo/' },
	{ label: '07 · Cooperación', href: '/relaciones/cooperacion/' },
	{ label: '08 · Afinidad', href: '/relaciones/afinidad/' },
	{ label: '09 · Super-ego', href: '/relaciones/super-ego/' },
	{ label: '10 · Extinción', href: '/relaciones/extincion/' },
	{ label: '11 · Cuasi-identidad', href: '/relaciones/cuasi-identidad/' },
	{ label: '12 · Conflicto', href: '/relaciones/conflicto/' },
	{ label: '13 · Beneficio', href: '/relaciones/beneficio/' },
	{ label: '14 · Supervisión', href: '/relaciones/supervision/' },
	{ label: 'Inversas y límites', href: '/relaciones/inversas-y-limites/' },
];

function makeLink(label: string, href: string, currentPath: string, extraClass?: string) {
	return {
		type: 'link' as const,
		label,
		href,
		isCurrent: currentPath === href,
		badge: undefined,
		attrs: extraClass ? { class: extraClass } : {},
	};
}

function makeGroup(label: string, items: NavItem[], currentPath: string) {
	return {
		type: 'group' as const,
		label,
		entries: items.map((item) => makeLink(item.label, item.href, currentPath)),
		collapsed: false,
		badge: undefined,
	};
}

function applyConfinedPagination(
	starlightRoute: { pagination: { prev: unknown; next: unknown } },
	sequence: NavItem[],
	currentPath: string
) {
	const idx = sequence.findIndex((item) => item.href === currentPath);
	if (idx === -1) {
		starlightRoute.pagination = { prev: undefined, next: undefined };
		return;
	}
	const prevItem = idx > 0 ? sequence[idx - 1] : undefined;
	const nextItem = idx < sequence.length - 1 ? sequence[idx + 1] : undefined;
	starlightRoute.pagination = {
		prev: prevItem ? makeLink(prevItem.label, prevItem.href, currentPath) : undefined,
		next: nextItem ? makeLink(nextItem.label, nextItem.href, currentPath) : undefined,
	};
}

function buildFunctionsSidebar(base: '/definiciones' | '/testimonios', introLabel: string, currentPath: string) {
	return [
		makeLink('← Volver a CognitiveNotes', '/', currentPath, 'cn-back-link'),
		makeLink(introLabel, `${base}/`, currentPath),
		makeGroup(
			'Pensamiento',
			[
				{ label: '[Te] Resultados', href: `${base}/te/` },
				{ label: '[Ti] Coherencia', href: `${base}/ti/` },
			],
			currentPath
		),
		makeGroup(
			'Sentimiento',
			[
				{ label: '[Fe] Grupo', href: `${base}/fe/` },
				{ label: '[Fi] Valor propio', href: `${base}/fi/` },
			],
			currentPath
		),
		makeGroup(
			'Sensación',
			[
				{ label: '[Se] Presente', href: `${base}/se/` },
				{ label: '[Si] Lo probado', href: `${base}/si/` },
			],
			currentPath
		),
		makeGroup(
			'Intuición',
			[
				{ label: '[Ne] Posibilidades', href: `${base}/ne/` },
				{ label: '[Ni] Un solo rumbo', href: `${base}/ni/` },
			],
			currentPath
		),
	];
}

function buildRelacionesSidebar(currentPath: string) {
	return [
		makeLink('← Volver a CognitiveNotes', '/', currentPath, 'cn-back-link'),
		makeLink('Inicio y matriz 16×16', '/relaciones/', currentPath),
		makeGroup(
			'Mismo terreno',
			[
				{ label: '01 · Dualidad', href: '/relaciones/dualidad/' },
				{ label: '02 · Activación', href: '/relaciones/activacion/' },
				{ label: '03 · Espejo', href: '/relaciones/espejo/' },
				{ label: '04 · Identidad', href: '/relaciones/identidad/' },
			],
			currentPath
		),
		makeGroup(
			'Afinidad parcial',
			[
				{ label: '05 · Semi-dualidad', href: '/relaciones/semi-dualidad/' },
				{ label: '06 · Espejismo', href: '/relaciones/espejismo/' },
				{ label: '07 · Cooperación', href: '/relaciones/cooperacion/' },
				{ label: '08 · Afinidad', href: '/relaciones/afinidad/' },
			],
			currentPath
		),
		makeGroup(
			'Contraste de fondo',
			[
				{ label: '09 · Super-ego', href: '/relaciones/super-ego/' },
				{ label: '10 · Extinción', href: '/relaciones/extincion/' },
				{ label: '11 · Cuasi-identidad', href: '/relaciones/cuasi-identidad/' },
				{ label: '12 · Conflicto', href: '/relaciones/conflicto/' },
			],
			currentPath
		),
		makeGroup(
			'Asimétricas',
			[
				{ label: '13 · Beneficio', href: '/relaciones/beneficio/' },
				{ label: '14 · Supervisión', href: '/relaciones/supervision/' },
			],
			currentPath
		),
		makeGroup(
			'Cierre y atlas',
			[
				{ label: 'Inversas y límites', href: '/relaciones/inversas-y-limites/' },
				{ label: 'Atlas de moléculas', href: '/moleculas/' },
			],
			currentPath
		),
	];
}

export const onRequest = defineRouteMiddleware((context) => {
	const { starlightRoute } = context.locals;
	const id = starlightRoute.id;

	if (id === 'definiciones' || id.startsWith('definiciones/')) {
		const currentPath = id === 'definiciones' ? '/definiciones/' : `/${id}/`;
		starlightRoute.sidebar = buildFunctionsSidebar('/definiciones', 'Guía introductoria', currentPath);
		applyConfinedPagination(starlightRoute, DEFINICIONES_SEQUENCE, currentPath);
		return;
	}

	if (id === 'testimonios' || id.startsWith('testimonios/')) {
		const currentPath = id === 'testimonios' ? '/testimonios/' : `/${id}/`;
		starlightRoute.sidebar = buildFunctionsSidebar('/testimonios', 'Inicio de Testimonios', currentPath);
		applyConfinedPagination(starlightRoute, TESTIMONIOS_SEQUENCE, currentPath);
		return;
	}

	if (id === 'relaciones' || id.startsWith('relaciones/') || id === 'moleculas' || id.startsWith('moleculas/')) {
		const currentPath = id === 'relaciones' ? '/relaciones/' : id === 'moleculas' ? '/moleculas/' : `/${id}/`;
		starlightRoute.sidebar = buildRelacionesSidebar(currentPath);
		if (currentPath === '/moleculas/') {
			starlightRoute.pagination = {
				prev: makeLink('← Relaciones entre personas', '/relaciones/', currentPath),
				next: makeLink('Definiciones de las 8 funciones', '/definiciones/', currentPath),
			};
		} else {
			applyConfinedPagination(starlightRoute, RELACIONES_SEQUENCE, currentPath);
		}
	}
});
