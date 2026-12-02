// Where the site is served (the Makefile passes SITE_ORIGIN and SITE_PATH;
// PR previews are served under a deeper path) and the hub's categories.
export const SITE = process.env.SITE_ORIGIN ?? 'https://olemussmann.github.io';
export const BASE = `${process.env.SITE_PATH ?? '/NEBULA_2.0'}/starlight-ported`;
export const CATEGORIES = ['Getting Started', 'Developing Software', 'Sharing Software'];
