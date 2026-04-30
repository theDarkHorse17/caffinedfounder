const express = require('express');
const fs = require('fs');
const path = require('path');
const os = require('os');

const app = express();
const PROJECT_ROOT = path.resolve('D:/Content/CaffinedFounder');
const PORT = 3333;

app.use(express.static(path.join(__dirname, 'public')));
app.use(express.json({ limit: '10mb' }));

// Security: ensure all file paths stay inside the project root
function safePath(inputPath) {
  if (!inputPath) throw new Error('Path required');
  const clean = inputPath.replace(/\.\./g, '').replace(/^[/\\]+/, '');
  const resolved = path.resolve(PROJECT_ROOT, clean);
  if (!resolved.startsWith(PROJECT_ROOT)) throw new Error('Access denied');
  return resolved;
}

function countMdFiles(relPath) {
  try {
    const full = path.join(PROJECT_ROOT, relPath);
    if (!fs.existsSync(full)) return 0;
    return fs.readdirSync(full).filter(f => f.endsWith('.md')).length;
  } catch { return 0; }
}

// GET /api/dir?path=scripts/drafts  — list directory contents
app.get('/api/dir', (req, res) => {
  try {
    const fullPath = safePath(req.query.path || '');
    if (!fs.existsSync(fullPath)) return res.json({ items: [] });

    const entries = fs.readdirSync(fullPath, { withFileTypes: true });
    const relBase = (req.query.path || '').replace(/\\/g, '/');

    const items = entries
      .filter(e => !e.name.startsWith('.') && !e.name.startsWith('node_modules'))
      .map(e => {
        const itemPath = relBase ? `${relBase}/${e.name}` : e.name;
        const stat = fs.statSync(path.join(fullPath, e.name));
        return {
          name: e.name,
          type: e.isDirectory() ? 'dir' : 'file',
          path: itemPath,
          ext: e.isDirectory() ? null : path.extname(e.name).toLowerCase(),
          mtime: stat.mtime.toISOString(),
          size: e.isDirectory() ? null : stat.size
        };
      })
      .sort((a, b) => {
        if (a.type !== b.type) return a.type === 'dir' ? -1 : 1;
        return new Date(b.mtime) - new Date(a.mtime);
      });

    res.json({ items });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// GET /api/file?path=goal.md  — read file
app.get('/api/file', (req, res) => {
  try {
    const fullPath = safePath(req.query.path);
    const content = fs.readFileSync(fullPath, 'utf8');
    const stat = fs.statSync(fullPath);
    res.json({ content, path: req.query.path, mtime: stat.mtime.toISOString() });
  } catch (err) {
    res.status(404).json({ error: err.message });
  }
});

// PUT /api/file?path=goal.md  — update existing file
app.put('/api/file', (req, res) => {
  try {
    const fullPath = safePath(req.query.path);
    fs.writeFileSync(fullPath, req.body.content, 'utf8');
    res.json({ success: true });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// POST /api/file  — create new file
app.post('/api/file', (req, res) => {
  try {
    const fullPath = safePath(req.body.path);
    if (fs.existsSync(fullPath)) return res.status(409).json({ error: 'File already exists' });
    fs.mkdirSync(path.dirname(fullPath), { recursive: true });
    fs.writeFileSync(fullPath, req.body.content || '', 'utf8');
    res.json({ success: true });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// GET /api/stats  — dashboard overview counts
app.get('/api/stats', (req, res) => {
  res.json({
    drafts: countMdFiles('scripts/drafts'),
    published: countMdFiles('scripts/published'),
    ideas: countMdFiles('ideas'),
    analytics: countMdFiles('analytics')
  });
});

app.listen(PORT, '0.0.0.0', () => {
  const nets = os.networkInterfaces();
  let networkIP = null;
  for (const name of Object.keys(nets)) {
    for (const net of nets[name]) {
      if (net.family === 'IPv4' && !net.internal) { networkIP = net.address; break; }
    }
    if (networkIP) break;
  }

  console.log('\n  CaffinedFounder Dashboard');
  console.log('  ─────────────────────────────────');
  console.log(`  Local:    http://localhost:${PORT}`);
  if (networkIP) console.log(`  Network:  http://${networkIP}:${PORT}  ← use this on phone/tablet`);
  console.log('  ─────────────────────────────────');
  console.log('  Ctrl+C to stop\n');
});
