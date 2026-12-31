import { createRoot } from 'react-dom/client'
import { useEffect, useState, type ReactNode } from 'react'
import { NotFound, Redirect } from './navigation'
import Home from '@/app/admin/workflows/page'
import All from '@/app/admin/workflows/all/page'
import Group from '@/app/admin/workflows/[group]/page'
import GroupMap from '@/app/admin/workflows/[group]/map/page'
import One from '@/app/admin/workflows/[group]/[id]/page'

const routeOf = () => { const h = location.hash; return h.startsWith('#/') ? h.slice(1) : null }

async function resolve(path: string): Promise<ReactNode> {
  const p = path.replace(/\/+$/, '').split('/').filter(Boolean) // admin workflows ...
  if (p[0] !== 'admin' || p[1] !== 'workflows') throw new NotFound()
  const r = p.slice(2)
  if (r.length === 0) return Home()
  if (r.length === 1 && r[0] === 'all') return All()
  if (r.length === 1) return Group({ params: Promise.resolve({ group: r[0] }) })
  if (r.length === 2 && r[1] === 'map') return GroupMap({ params: Promise.resolve({ group: r[0] }) })
  if (r.length === 2) return One({ params: Promise.resolve({ group: r[0], id: r[1] }) })
  throw new NotFound()
}

function App() {
  const [path, setPath] = useState(routeOf() ?? '/admin/workflows')
  const [page, setPage] = useState<ReactNode>(null)
  useEffect(() => {
    const on = () => { const r = routeOf(); if (r && r !== path) setPath(r) }
    addEventListener('hashchange', on); addEventListener('popstate', on)
    return () => { removeEventListener('hashchange', on); removeEventListener('popstate', on) }
  }, [path])
  useEffect(() => {
    let live = true
    resolve(path).then(el => { if (live) { setPage(el); document.title = 'VSS Admin (mock-up)' } }, e => {
      if (e instanceof Redirect) { history.replaceState(null, '', '#' + e.to); setPath(e.to); return }
      if (live) setPage(<div className="p-10 text-slate-600">Page not found: {path}. <a className="text-indigo-700 underline" href="#/admin/workflows">Workflows</a></div>)
    })
    if (!location.hash.startsWith('#n-')) scrollTo(0, 0)
    return () => { live = false }
  }, [path])
  return <>
    <div className="sticky top-0 z-50 flex items-center gap-3 bg-amber-300 px-3 py-1 text-[13px] text-amber-950">
      <b className="tracking-wider">MOCK-UP</b>
      <span className="flex-1 truncate rounded bg-white/70 px-2 py-0.5 font-mono text-[12px]">vsstechnology.com{path}</span>
      <a className="underline" href="#/admin/workflows">Workflows</a>
      <a className="underline" href="#/admin/workflows/all">Big map</a>
    </div>
    <div key={path}>{page}</div>
  </>
}
createRoot(document.getElementById('root')!).render(<App />)
