// Module 5. These are invented runs, never exports of student traces.
// The two strings below come from the starter's default simulated search.
import { pathToFileURL } from 'node:url'
import { openTraceText } from 'agent-inspect/readers'
import { defineTraceContract, evaluateTraceContractDecision } from 'agent-inspect/checks'

const lookup = {
  'capital of France': 'The capital of France is Paris, with a population of about 2.1 million.',
  'France capital city': "Information about 'France capital city': This is a simulated search result. In production, this would connect to a real search API."
}

// Change one input at a time, predict the result, then run the file again.
export const cases = [
  { run: 'R1', query: 'capital of France', inputId: 's' },
  { run: 'R2', query: 'France capital city', inputId: 's' },
  { run: 'R3', query: 'capital of France', inputId: 'n' },
  { run: 'R4', query: 'capital of France' }
]

// This experimental check compares recorded IDs and timing. It cannot judge text.
const rule = defineTraceContract({ steps: { prerequisite: {
  action: { kind: 'LLM', name: 'llm:answer' },
  requires: { kind: 'TOOL', name: 'tool:search', status: 'ok' },
  scope: ['attributes.turn'],
  reference: { selected: ['eventId'], received: { paths: ['attributes.inputId'] } },
  reuse: 'reusable',
  minimumActions: 1
} } })

const time = ms => new Date(Date.UTC(2026, 0, 1) + ms).toISOString()

export function eventsFor({ run, query, inputId }) {
  if (!Object.hasOwn(lookup, query)) throw new Error('Use one of the two simulated queries.')
  const event = (eventId, kind, name, start, end, attributes) => ({
    schemaVersion: '1.0', runId: run, eventId, kind, name, status: 'ok',
    timestamp: time(start), startedAt: time(start), endedAt: time(end),
    source: { type: 'manual', name: 'synthetic' }, confidence: 'explicit', attributes
  })
  // We control the whole window here. Never assume this about a real trace.
  return [
    event('root', 'RUN', 'example', 0, 50, {
      coverage: { status: 'complete', source: 'fixture', window: { start: time(0), end: time(50) } }
    }),
    event('n', 'LOGIC', 'notes', 1, 5, { turn: 1, text: 'Answer both parts.' }),
    event('s', 'TOOL', 'tool:search', 10, 20, { turn: 1, query, text: lookup[query] }),
    event('a', 'LLM', 'llm:answer', 25, 30, { turn: 1, inputId, capital: 'Paris' }),
    event('z', 'LLM', 'llm:summary', 40, 45, { turn: 1, inputId: 's' })
  ]
}

export async function check(events) {
  // JSON serialization omits a missing inputId. Missing and different are distinct.
  const text = events.map(event => JSON.stringify(event)).join('\n') + '\n'
  const read = await openTraceText(text)
  const { decision, result } = evaluateTraceContractDecision({ read }, rule, { strict: true })
  if (result.diagnostics.length) throw new Error(JSON.stringify(result.diagnostics))
  const finding = decision.prerequisiteFindings.find(f => f.actionEventId === 'a')
  if (!finding) throw new Error('Expected a finding for the answer.')
  return finding
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  for (const example of cases) {
    const events = eventsFor(example)
    const finding = await check(events)
    console.log(example.run, 'answer input:', example.inputId ?? 'unrecorded', 'delivery:', finding.decision)
    console.log('  Search returned:', events.find(e => e.eventId === 's').attributes.text)
  }
}
