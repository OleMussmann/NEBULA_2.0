// Study views: headings get ids derived from their slide's id
// (<slide>--h1, --h2, ...). Automatic ids would repeat the slide ids that
// build_study.py puts on each <section class="study-slide" id="..."> (a
// slide titled "About copyright" is #about-copyright). Astro keeps ids that
// are already set, so the table of contents uses these too.
// A Sätteri hast plugin (Astro's Markdown processor); nodes are visited in
// document order.
const SECTION = /<section class="study-slide" id="([^"]+)">/;

export function studyHeadingIds() {
	let slide = null;
	let n = 0;
	return {
		name: 'study-heading-ids',
		raw(node) {
			const m = SECTION.exec(node.value);
			if (m) [slide, n] = [m[1], 0];
		},
		element: {
			filter: ['h1', 'h2', 'h3', 'h4', 'h5', 'h6'],
			visit(node, ctx) {
				if (slide && typeof node.properties?.id !== 'string') ctx.setProperty(node, 'id', `${slide}--h${++n}`);
			},
		},
	};
}
