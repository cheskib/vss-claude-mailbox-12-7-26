import type { ReactNode, AnchorHTMLAttributes } from 'react'
type P = AnchorHTMLAttributes<HTMLAnchorElement> & { href: string; children?: ReactNode; prefetch?: boolean }
export default function Link({ href, target, rel, prefetch, ...rest }: P) {
  const internal = href.startsWith('/')
  return <a {...rest} href={internal ? '#' + href : href} target={internal ? undefined : target} rel={internal ? undefined : rel} />
}
