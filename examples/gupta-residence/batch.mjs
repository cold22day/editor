import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';
import fs from 'node:fs';
const calls = JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const out = process.argv[3];
const t = new StdioClientTransport({ command: 'pascal', args: ['mcp','connect'], env: { ...process.env, PASCAL_SERVER_SCRIPT_COMPILE: '1' } });
const c = new Client({ name: 'cli', version: '1' });
await c.connect(t);
const results = [];
for (const [name, args] of calls) {
  const r = await c.callTool({ name, arguments: args }, { timeout: 900000 });
  const v = r.structuredContent ?? r.content;
  results.push({ name, isError: r.isError, v });
  console.error(name, r.isError ? 'ERROR' : 'ok');
}
fs.writeFileSync(out, JSON.stringify(results, null, 1));
await c.close();
