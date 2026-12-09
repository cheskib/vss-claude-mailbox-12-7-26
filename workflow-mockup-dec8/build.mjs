import { build } from '/home/user/virtual-shelf-shopping/node_modules/esbuild/lib/main.js'
import postcss from '/home/user/virtual-shelf-shopping/node_modules/postcss/lib/postcss.js'
import tw from '/home/user/virtual-shelf-shopping/node_modules/@tailwindcss/postcss/dist/index.js'
import { readFileSync, writeFileSync } from 'fs'
const S = '/tmp/claude-0/s/264496963436/scratchpad/site/src', R = '/home/user/virtual-shelf-shopping'
const js = await build({ entryPoints: [S + '/main.tsx'], bundle: true, write: false, minify: true, format: 'iife', jsx: 'automatic',
  define: { 'process.env.NODE_ENV': '"production"' }, nodePaths: [R + '/node_modules'], absWorkingDir: R,
  alias: { 'next/link': S + '/link.tsx', 'next/navigation': S + '/navigation.ts', '@/lib/access/page.server': S + '/gate.ts', '@': R }, logLevel: 'warning' })
const css = await postcss([tw({ base: R })]).process(readFileSync(S + '/style.css', 'utf8'), { from: R + '/app/_mock.css' })
const code = js.outputFiles[0].text.replace(/<\/script/gi, '<\\/script')
writeFileSync('/tmp/claude-0/s/264496963436/scratchpad/site/index.html', `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Workflows mock-up</title><style>${css.css}</style></head><body><div id="root"></div><script>${code}</script></body></html>`)
console.log('ok', Math.round(code.length / 1024) + 'KB js', Math.round(css.css.length / 1024) + 'KB css')
