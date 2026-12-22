#!/usr/bin/env node
/**
 * Builds the ZIP to upload at https://platform.openai.com/plugins ("Upload new or existing plugin").
 *
 *   node chatgpt/build.mjs --developer "Your verified name" --demo https://link.to/your-demo-video
 *
 * The ZIP holds plugin.json, mcp.json and assets/ at its root, which is the layout OpenAI's portable plugin format
 * asks for. Two values are left out of the repository on purpose and given here instead:
 *
 *   --developer  the name the listing shows as its developer. It has to match the identity verified in your OpenAI
 *                organisation settings, so it is yours to choose; the repository keeps "AI Trainer Board".
 *   --demo       the link to the walkthrough video reviewers watch (required before "Submit for review").
 *
 * Without them the ZIP is still built (useful for a first upload that only checks the package), and the script says
 * what is missing. It also checks every limit the portal enforces, so a mistake shows here and not after an upload.
 * Needs only Node and the `zip` command that macOS and Linux have.
 */
import { execFileSync } from 'node:child_process'
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = dirname(fileURLToPath(import.meta.url))
const arg = (name) => {
  const i = process.argv.indexOf(`--${name}`)
  return i > 0 ? (process.argv[i + 1] ?? '').trim() : ''
}

const plugin = JSON.parse(readFileSync(join(HERE, 'plugin.json'), 'utf8'))
const mcp = JSON.parse(readFileSync(join(HERE, 'mcp.json'), 'utf8'))
const openai = plugin.extensions['com.openai']
const { interface: listing, review } = openai

const developer = arg('developer')
const demo = arg('demo')
if (developer) listing.developerName = developer
if (demo) review.demo_recording_url = demo

/** What the portal would refuse, checked here first. */
export function problems(plugin, mcp, root) {
  const out = []
  const need = (ok, message) => void (ok || out.push(message))
  const { interface: i, review: r } = plugin.extensions['com.openai']
  const https = (url) => typeof url === 'string' && /^https:\/\/\S+$/.test(url) && url.length <= 1024

  need(/^[a-z0-9]+(-[a-z0-9]+)*$/.test(plugin.name) && plugin.name.length <= 64, 'name: lowercase letters, numbers and single hyphens, up to 64 characters')
  need(/^\d+\.\d+\.\d+$/.test(plugin.version), 'version: three numbers, like 1.0.0')
  need((plugin.keywords ?? []).length <= 25, 'keywords: 25 at most')
  need(i.displayName && i.displayName.length <= 30, 'displayName: required, 30 characters at most')
  need(i.shortDescription && i.shortDescription.length <= 30, 'shortDescription: required, 30 characters at most')
  need(i.longDescription && i.longDescription.length <= 4000, 'longDescription: required, 4,000 characters at most')
  need(i.developerName && i.developerName.length <= 80, 'developerName: required, 80 characters at most')
  need(!!i.category, 'category: required')
  need((i.capabilities ?? []).length <= 20 && (i.capabilities ?? []).every((c) => c.length <= 120), 'capabilities: 20 at most, 120 characters each')
  for (const key of ['websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL']) need(https(i[key]), `${key}: an https address`)
  const prompts = [].concat(i.defaultPrompt ?? [])
  need(prompts.length <= 3 && prompts.every((p) => p.length <= 128) && new Set(prompts).size === prompts.length && !prompts.some((p) => p.includes('@')), 'defaultPrompt: up to three, different, 128 characters each, no @mentions')
  for (const key of ['brandColor', 'brandColorDark']) need(i[key] === undefined || /^#[0-9A-Fa-f]{6}$/.test(i[key]), `${key}: #RRGGBB`)
  for (const key of ['composerIcon', 'logo']) {
    const file = i[key]
    const ok = typeof file === 'string' && file.startsWith('./') && existsSync(join(root, file))
    need(ok, `${key}: a file inside the package, written as ./assets/…`)
    if (ok) need(statSync(join(root, file)).size <= 5 * 1024 * 1024, `${key}: 5 MiB at most`)
  }
  // Pricing and promotion words are not allowed in a listing's name or descriptions.
  const sales = /\b(free|discount|trial|subscription|cheapest|best|official|#1)\b/i
  for (const key of ['displayName', 'shortDescription', 'longDescription']) need(!sales.test(i[key] ?? ''), `${key}: no pricing or promotion words ("free", "best", "official" …)`)

  const servers = Object.values(mcp.mcpServers ?? {})
  need(servers.length === 1, 'mcp.json: exactly one server')
  const server = servers[0] ?? {}
  need(server.type === 'streamable-http' && https(server.url), 'mcp.json: a streamable-http server at an https address')
  need(server.extensions?.['com.openai']?.auth?.type === 'none', 'mcp.json: auth.type "none" (the server has no sign-in)')
  need(!server.headers || !Object.keys(server.headers).length, 'mcp.json: no headers (a public submission may not carry any)')

  const positive = r.test_cases?.positive ?? []
  const negative = r.test_cases?.negative ?? []
  need(positive.length === 5, 'review: exactly five positive test cases')
  need(positive.every((c) => c.description && c.prompt && c.tools_triggered && c.expected_behavior), 'review: each positive case has description, prompt, tools_triggered and expected_behavior')
  need(negative.length === 3 && negative.every((c) => c.description && c.prompt), 'review: exactly three negative test cases, each with description and prompt')
  need(!('test_credentials' in r) && !('reviewer_instructions' in r), 'review: no credentials or reviewer instructions in the package')
  return out
}

const found = problems(plugin, mcp, HERE)
if (found.length) {
  console.error(`✖ Package — ${found.length} thing${found.length === 1 ? '' : 's'} to fix:\n${found.map((p) => `  - ${p}`).join('\n')}`)
  process.exit(1)
}

const stage = mkdtempSync(join(tmpdir(), 'chatgpt-plugin-'))
const outDir = join(HERE, 'out')
const zip = join(outDir, `${plugin.name}-${plugin.version}.zip`)
try {
  writeFileSync(join(stage, 'plugin.json'), JSON.stringify(plugin, null, 2) + '\n')
  writeFileSync(join(stage, 'mcp.json'), JSON.stringify(mcp, null, 2) + '\n')
  cpSync(join(HERE, 'assets'), join(stage, 'assets'), { recursive: true })
  mkdirSync(outDir, { recursive: true })
  rmSync(zip, { force: true })
  execFileSync('zip', ['-r', '-q', '-X', zip, 'plugin.json', 'mcp.json', 'assets'], { cwd: stage })
} finally {
  rmSync(stage, { recursive: true, force: true })
}

const waiting = [!developer && '--developer (the listing still says "AI Trainer Board")', !review.demo_recording_url && '--demo (needed before "Submit for review")'].filter(Boolean)
console.log(`✔ Package — ${zip} · ${Math.round(statSync(zip).size / 1024)} KB · server ${Object.values(mcp.mcpServers)[0].url}`)
if (waiting.length) console.log(`⚠ Not given — ${waiting.join(' · ')}`)
