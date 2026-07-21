import { cp, mkdir, rm } from 'node:fs/promises'
import { resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = resolve(fileURLToPath(new URL('..', import.meta.url)))
const publicDir = resolve(root, 'public')

await mkdir(publicDir, { recursive: true })
await rm(resolve(publicDir, 'data'), { recursive: true, force: true })
await rm(resolve(publicDir, 'reports'), { recursive: true, force: true })
await cp(resolve(root, 'data'), resolve(publicDir, 'data'), { recursive: true })
await cp(resolve(root, 'reports'), resolve(publicDir, 'reports'), { recursive: true })
console.log('Synced knowledge-base data into public/data and public/reports')
