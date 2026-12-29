import sharp from 'sharp'
import { mkdir, readdir } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'

const output = new URL('../public/previews/', import.meta.url)
await mkdir(output, { recursive: true })
const models = await readdir(new URL('../public/models/', import.meta.url))
for (const model of models.filter(file => file.endsWith('.glb'))) {
  const name = model.slice(0, -4)
  const input = new URL('../renders/' + name + '.png', import.meta.url)
  const image = sharp(fileURLToPath(input))
  const { hasAlpha } = await image.metadata()
  if (!hasAlpha) throw new Error('Expected transparent render for ' + name)
  await image.trim({ threshold: 4 }).resize({ width: 720, withoutEnlargement: true })
    .webp({ quality: 87 }).toFile(fileURLToPath(new URL(name + '.webp', output)))
}
