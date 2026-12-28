'use strict'
const fs = require('node:fs')
const path = require('node:path')
const readline = require('node:readline')

// Never infer writes from tool input, commands, user messages or file mtimes.
async function turnWrites(event) {
  if (!event.transcript_path) throw Error('缺少会话记录')
  const input = fs.createReadStream(event.transcript_path, {encoding:'utf8'})
  const lines = readline.createInterface({input, crlfDelay:Infinity})
  const writes = new Map()
  const seen = new Set()
  let session, active = false, found = false
  function add(file, change) {
    const key = path.resolve(event.cwd,file)
    if (!writes.has(key)) writes.set(key,[])
    writes.get(key).push(change)
  }
  try {
    for await (const line of lines) {
      if (!line.trim()) continue
      const {type,payload:p} = JSON.parse(line)
      if (type === 'session_meta') {
        const next = p.session_id || p.id
        if (session !== next) active = false
        session = next
      }
      if (type !== 'event_msg' || session !== event.session_id) continue
      if (p.type === 'task_started') {
        active = p.turn_id === event.turn_id
        found ||= active
      }
      if (!active || p.turn_id !== event.turn_id || (p.thread_id && p.thread_id !== session)) continue
      const item = p.type === 'item_completed' ? p.item : null
      const command = item?.type === 'CommandExecution' ? item :
        p.type === 'exec_command_end' ? p : null
      const patch = item?.type === 'FileChange' ? item :
        p.type === 'patch_apply_end' && p.success === true ? p :
        command?.exit_code === 0 && command.changes ? command : null
      if (!patch || (patch.status && patch.status !== 'completed')) continue
      const id = patch.id || patch.call_id
      if (id && seen.has(id)) continue
      if (id) seen.add(id)
      for (const [file,change] of Object.entries(patch.changes)) {
        if (change.move_path) {
          // A move needs both baselines. Avoid attributing an overwritten target.
          add(file,{type:'unsupported'})
          add(change.move_path,{type:'unsupported'})
        } else add(file,change)
      }
    }
  } finally {
    input.destroy()
  }
  if (!found) throw Error('会话记录未匹配本轮')
  return writes
}

// Reconstruct the exact result from the prompt baseline. Additional edits
// to the same file invalidate attribution, even if the path matches.
function applyUpdate(source,diff) {
  const rows = source.match(/[^\n]*\n|[^\n]+$/g) || []
  const output = []
  let cursor = 0, hunk
  const valid = () => !hunk || (hunk.old === 0 && hunk.next === 0)
  const lines = diff.match(/[^\n]*\n|[^\n]+$/g) || []
  for (let i=0; i<lines.length; i++) {
    let line = lines[i]
    const header = /^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@/.exec(line)
    if (header) {
      if (!valid()) return
      hunk = {old:Number(header[2] ?? 1),next:Number(header[4] ?? 1)}
      const start = Number(header[1]) - (hunk.old ? 1 : 0)
      if (start < cursor || start > rows.length) return
      output.push(rows.slice(cursor,start).join(''))
      cursor = start
      continue
    }
    if (!hunk || !' +-'.includes(line[0])) return
    if (lines[i+1]?.trimEnd() === '\\ No newline at end of file') {
      line = line.replace(/\n$/,'')
      i++
    }
    if (line[0] !== '+') {
      if (rows[cursor++] !== line.slice(1)) return
      hunk.old--
    }
    if (line[0] !== '-') {
      output.push(line.slice(1))
      hunk.next--
    }
  }
  if (hunk && valid()) return output.join('') + rows.slice(cursor).join('')
}

function matchesWrites(old,now,changes) {
  let value = old === null ? null : old.toString()
  for (const change of changes) {
    if (change.type === 'add' && value === null) value = change.content
    else if (change.type === 'delete' && value === change.content) value = null
    else if (change.type === 'update' && typeof value === 'string')
      value = applyUpdate(value,change.unified_diff)
    else return false
    if (value === undefined) return false
  }
  return value === null ? now === null : !!now && now.equals(Buffer.from(value))
}
module.exports = {turnWrites,matchesWrites}
