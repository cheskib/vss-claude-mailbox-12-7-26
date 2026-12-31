export class NotFound extends Error {}
export class Redirect extends Error { constructor(public to: string) { super(to) } }
export function notFound(): never { throw new NotFound() }
export function redirect(to: string): never { throw new Redirect(to) }
export function useRouter() { return { push: (h: string) => { location.hash = h } } }
export function usePathname() { return location.hash.slice(1) }
