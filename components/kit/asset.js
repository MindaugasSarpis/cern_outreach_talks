// A public asset path ("/figures/x.jpg") under the build's base, for paths
// that reach a component as a prop: Vite rewrites src in a slide's markup,
// not in a prop, and on GitHub Pages the deck lives under /<repo>/<talk>/.
export function asset(p) {
  if (!p || !p.startsWith('/') || p.startsWith('//')) return p
  const base = (import.meta.env.BASE_URL || '/').replace(/\/$/, '')
  return p.startsWith(base + '/') && base ? p : base + p
}
