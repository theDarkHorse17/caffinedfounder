/* ─── State ─────────────────────────────────────────────── */
const state = {
  currentSection: 'home',
  currentFilePath: null,
  currentFileContent: '',
  editMode: false,
  currentPostTab: 'reels',
  newFileFolder: '',
  sidebarOpen: false
};

const PHASES = [
  { name: 'Phase 1 — Foundation',      date: 'May 2026',  target: '150–200',  ceiling: 200 },
  { name: 'Phase 2 — Early Traction',  date: 'Aug 2026',  target: '2,500',    ceiling: 2500 },
  { name: 'Phase 3 — Acceleration',    date: 'Oct 2026',  target: '5,000',    ceiling: 5000 },
  { name: 'Phase 4 — Final Push',      date: 'Dec 2026',  target: '10,000',   ceiling: 10000 }
];

const DOCS = [
  { file: 'goal.md',       name: 'Goal',       icon: '◎', desc: 'Primary objective, milestones, and success metrics' },
  { file: 'persona.md',    name: 'Persona',    icon: '◈', desc: 'Character, voice, tone — living document' },
  { file: 'philosophy.md', name: 'Philosophy', icon: '✦', desc: 'Intellectual pillars, content angles, tensions' },
  { file: 'content.md',    name: 'Content',    icon: '✎', desc: 'Formats, script structure, voice rules, topics bank' },
  { file: 'growth.md',     name: 'Growth',     icon: '◉', desc: 'Instagram tactics, growth phases, analytics' },
  { file: 'work.md',       name: 'Work',       icon: '❖', desc: 'Workflows, procedures, skill registry, folder map' },
  { file: 'CLAUDE.md',     name: 'CLAUDE.md',  icon: '⚡', desc: 'Master instructions — how Claude operates here' }
];

/* ─── API helpers ───────────────────────────────────────── */
async function apiGet(path) {
  const res = await fetch(path);
  return res.json();
}
async function apiPut(path, data) {
  const res = await fetch(path, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
  return res.json();
}
async function apiPost(path, data) {
  const res = await fetch(path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
  return res.json();
}

function enc(str) { return encodeURIComponent(str); }

/* ─── Navigation ────────────────────────────────────────── */
function navigate(section) {
  document.querySelectorAll('.nav-btn').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.section === section);
  });
  document.querySelectorAll('.section').forEach(s => {
    s.classList.toggle('active', s.id === `section-${section}`);
  });
  state.currentSection = section;
  closeSidebar();
  const loaders = { home: loadHome, scripts: loadScripts, posts: loadPosts, ideas: loadIdeas, docs: loadDocs, analytics: loadAnalytics };
  if (loaders[section]) loaders[section]();
}

function toggleSidebar() {
  state.sidebarOpen = !state.sidebarOpen;
  document.getElementById('sidebar').classList.toggle('open', state.sidebarOpen);
  document.getElementById('sidebar-overlay').classList.toggle('open', state.sidebarOpen);
}
function closeSidebar() {
  state.sidebarOpen = false;
  document.getElementById('sidebar').classList.remove('open');
  document.getElementById('sidebar-overlay').classList.remove('open');
}

/* ─── HOME ──────────────────────────────────────────────── */
async function loadHome() {
  const now = new Date();
  document.getElementById('today-date').textContent = now.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });

  const [stats, growthData] = await Promise.all([
    apiGet('/api/stats'),
    apiGet(`/api/file?path=${enc('growth.md')}`)
  ]);

  // Parse follower count from growth.md
  const match = growthData.content?.match(/Starting point.*?:\s*\*\*(\d[\d,]*)\*\*/);
  const followers = match ? parseInt(match[1].replace(/,/g, '')) : 30;

  // Update sidebar chip
  document.getElementById('follower-count').textContent = followers.toLocaleString();

  // Stats cards
  document.getElementById('stats-grid').innerHTML = `
    <div class="stat-card">
      <div class="stat-value">${followers.toLocaleString()}</div>
      <div class="stat-label">Followers</div>
    </div>
    <div class="stat-card">
      <div class="stat-value">${stats.drafts}</div>
      <div class="stat-label">Script Drafts</div>
    </div>
    <div class="stat-card">
      <div class="stat-value">${stats.published}</div>
      <div class="stat-label">Published</div>
    </div>
    <div class="stat-card">
      <div class="stat-value">${stats.ideas}</div>
      <div class="stat-label">Ideas</div>
    </div>
  `;

  // Progress bar
  const target = 10000;
  const pct = ((followers / target) * 100).toFixed(2);
  document.getElementById('progress-card').outerHTML = `
    <div class="progress-card" id="progress-card">
      <div class="progress-header">
        <span class="progress-title">Path to 10k</span>
        <span class="progress-pct">${pct}%</span>
      </div>
      <div class="progress-track">
        <div class="progress-fill" style="width:${Math.min(parseFloat(pct), 100)}%"></div>
      </div>
      <div class="progress-labels">
        <span>${followers.toLocaleString()} followers</span>
        <span>${(target - followers).toLocaleString()} to go</span>
      </div>
    </div>
  `;

  // Phase cards
  const currentPhaseIdx = PHASES.findIndex(p => followers < p.ceiling);
  document.getElementById('phase-grid').innerHTML = PHASES.map((p, i) => `
    <div class="phase-card ${i === currentPhaseIdx ? 'current' : ''}">
      <div class="phase-label">${i === currentPhaseIdx ? '▶ CURRENT' : `Phase ${i + 1}`}</div>
      <div class="phase-name-text">${p.name.replace(/Phase \d — /, '')}</div>
      <div class="phase-date">${p.date}</div>
      <div class="phase-target">Target: ${p.target}</div>
    </div>
  `).join('');

  // Quick doc links
  document.getElementById('quick-docs').innerHTML = DOCS.map(d => `
    <button class="quick-doc-btn" onclick="openFile('${d.file}')">
      <div class="quick-doc-name">${d.icon} ${d.name}</div>
      <div class="quick-doc-desc">${d.desc}</div>
    </button>
  `).join('');
}

/* ─── SCRIPTS ───────────────────────────────────────────── */
async function loadScripts() {
  const [drafts, published] = await Promise.all([
    apiGet('/api/dir?path=scripts%2Fdrafts'),
    apiGet('/api/dir?path=scripts%2Fpublished')
  ]);

  const draftFiles = (drafts.items || []).filter(i => i.ext === '.md');
  const pubFiles   = (published.items || []).filter(i => i.ext === '.md');

  document.getElementById('drafts-count').textContent = draftFiles.length;
  document.getElementById('published-count').textContent = pubFiles.length;

  renderFileList('scripts-drafts-list', draftFiles);
  renderFileList('scripts-published-list', pubFiles);
}

/* ─── POSTS ─────────────────────────────────────────────── */
async function loadPosts() {
  switchPostTab(state.currentPostTab);
}

async function switchPostTab(tab) {
  state.currentPostTab = tab;
  document.querySelectorAll('.tab').forEach(t => t.classList.toggle('active', t.dataset.tab === tab));

  const tabLabels = { reels: 'New Reel', carousels: 'New Carousel', captions: 'New Caption' };
  const btn = document.getElementById('posts-new-btn');
  btn.textContent = `+ ${tabLabels[tab] || 'New Post'}`;
  btn.onclick = () => showNewFileModal(`posts/${tab}`, tabLabels[tab]);

  const data = await apiGet(`/api/dir?path=${enc(`posts/${tab}`)}`);
  renderFileList('posts-content', (data.items || []).filter(i => i.ext === '.md'));
}

/* ─── IDEAS ─────────────────────────────────────────────── */
async function loadIdeas() {
  const data = await apiGet('/api/dir?path=ideas');
  renderFileList('ideas-list', (data.items || []).filter(i => i.ext === '.md'));
}

async function captureIdea() {
  const content = document.getElementById('idea-input').value.trim();
  const titleRaw = document.getElementById('idea-title').value.trim();
  if (!content) { showToast('Write something first.', 'error'); return; }

  const slug = titleRaw
    || `idea-${new Date().toISOString().slice(0, 10)}-${Math.random().toString(36).slice(2, 6)}`;
  const filename = slug.endsWith('.md') ? slug : `${slug}.md`;
  const filePath = `ideas/${filename}`;

  const res = await apiPost('/api/file', { path: filePath, content });
  if (res.success) {
    document.getElementById('idea-input').value = '';
    document.getElementById('idea-title').value = '';
    showToast('Idea captured', 'success');
    loadIdeas();
  } else {
    showToast(res.error || 'Failed to save', 'error');
  }
}

/* ─── DOCS ──────────────────────────────────────────────── */
function loadDocs() {
  document.getElementById('doc-cards').innerHTML = DOCS.map(d => `
    <div class="doc-card" onclick="openFile('${d.file}')">
      <div class="doc-card-icon">${d.icon}</div>
      <div class="doc-card-title">${d.name}</div>
      <div class="doc-card-path">${d.file}</div>
      <div class="doc-card-desc">${d.desc}</div>
    </div>
  `).join('');
}

/* ─── ANALYTICS ─────────────────────────────────────────── */
async function loadAnalytics() {
  const data = await apiGet('/api/dir?path=analytics');
  const files = (data.items || []).filter(i => i.ext === '.md').sort((a, b) => b.name.localeCompare(a.name));
  renderFileList('analytics-list', files);
}

/* ─── File list renderer ─────────────────────────────────── */
function renderFileList(containerId, items) {
  const el = document.getElementById(containerId);
  if (!el) return;
  if (!items || items.length === 0) {
    el.innerHTML = '<div class="file-empty">Nothing here yet.</div>';
    return;
  }
  el.innerHTML = items.map(item => {
    const date = item.mtime
      ? new Date(item.mtime).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' })
      : '';
    const displayName = item.name.replace(/\.md$/, '');
    return `
      <div class="file-item" onclick="openFile('${item.path}')">
        <span class="file-icon">◎</span>
        <span class="file-name">${displayName}</span>
        <span class="file-date">${date}</span>
      </div>
    `;
  }).join('');
}

/* ─── File viewer / editor ───────────────────────────────── */
async function openFile(filePath) {
  state.currentFilePath = filePath;
  state.editMode = false;

  const panel   = document.getElementById('file-panel');
  const overlay = document.getElementById('panel-overlay');
  const titleEl = document.getElementById('panel-title');
  const body    = document.getElementById('panel-body');
  const btnEdit = document.getElementById('btn-edit');
  const btnSave = document.getElementById('btn-save');

  titleEl.textContent = filePath;
  body.innerHTML = '<div class="loading">Loading...</div>';
  body.classList.remove('edit-mode');
  panel.classList.add('open');
  overlay.classList.add('open');
  btnEdit.textContent = 'Edit';
  btnEdit.style.display = '';
  btnSave.style.display = 'none';

  const data = await apiGet(`/api/file?path=${enc(filePath)}`);
  if (data.error) {
    body.innerHTML = `<div style="color:var(--red);padding:4px">${data.error}</div>`;
    return;
  }

  state.currentFileContent = data.content;
  body.innerHTML = `<div class="md">${marked.parse(data.content)}</div>`;
}

function closePanel() {
  document.getElementById('file-panel').classList.remove('open');
  document.getElementById('panel-overlay').classList.remove('open');
  state.currentFilePath = null;
  state.editMode = false;
}

function toggleEditMode() {
  const body    = document.getElementById('panel-body');
  const btnEdit = document.getElementById('btn-edit');
  const btnSave = document.getElementById('btn-save');

  state.editMode = !state.editMode;

  if (state.editMode) {
    // Switch to editor
    const ta = document.createElement('textarea');
    ta.className = 'panel-editor';
    ta.id = 'panel-editor';
    ta.value = state.currentFileContent;
    body.innerHTML = '';
    body.appendChild(ta);
    body.classList.add('edit-mode');
    ta.focus();
    btnEdit.textContent = 'Preview';
    btnSave.style.display = '';
  } else {
    // Switch back to preview
    const editor = document.getElementById('panel-editor');
    if (editor) state.currentFileContent = editor.value;
    body.innerHTML = `<div class="md">${marked.parse(state.currentFileContent)}</div>`;
    body.classList.remove('edit-mode');
    btnEdit.textContent = 'Edit';
    btnSave.style.display = 'none';
  }
}

async function saveCurrentFile() {
  const editor = document.getElementById('panel-editor');
  if (!state.currentFilePath) return;

  const content = editor ? editor.value : state.currentFileContent;
  const res = await apiPut(`/api/file?path=${enc(state.currentFilePath)}`, { content });

  if (res.success) {
    state.currentFileContent = content;
    showToast('Saved', 'success');
    // Reload section data so file lists reflect changes
    const reloaders = { home: loadHome, scripts: loadScripts, posts: loadPosts, ideas: loadIdeas, docs: loadDocs, analytics: loadAnalytics };
    if (reloaders[state.currentSection]) reloaders[state.currentSection]();
  } else {
    showToast(res.error || 'Save failed', 'error');
  }
}

/* ─── New file modal ─────────────────────────────────────── */
function showNewFileModal(folder, label) {
  state.newFileFolder = folder;
  document.getElementById('modal-title').textContent = `New ${label || 'File'} → ${folder}/`;
  document.getElementById('modal-filename').value = '';
  document.getElementById('modal-content').value = '';
  document.getElementById('modal-overlay').classList.add('open');
  setTimeout(() => document.getElementById('modal-filename').focus(), 50);
}

function closeModal() {
  document.getElementById('modal-overlay').classList.remove('open');
}

async function createNewFile() {
  const raw = document.getElementById('modal-filename').value.trim();
  const content = document.getElementById('modal-content').value;
  if (!raw) { showToast('Enter a filename', 'error'); return; }

  const filename = raw.endsWith('.md') ? raw : `${raw}.md`;
  const filePath = `${state.newFileFolder}/${filename}`;

  const res = await apiPost('/api/file', { path: filePath, content });
  if (res.success) {
    closeModal();
    showToast('Created', 'success');
    // Reload current section then open the new file
    const reloaders = { home: loadHome, scripts: loadScripts, posts: loadPosts, ideas: loadIdeas, docs: loadDocs, analytics: loadAnalytics };
    if (reloaders[state.currentSection]) await reloaders[state.currentSection]();
    openFile(filePath);
  } else {
    showToast(res.error || 'Could not create file', 'error');
  }
}

/* ─── Toast ─────────────────────────────────────────────── */
let _toastTimer = null;
function showToast(msg, type = '') {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.className = `toast ${type} show`;
  clearTimeout(_toastTimer);
  _toastTimer = setTimeout(() => el.classList.remove('show'), 3000);
}

/* ─── Keyboard shortcuts ─────────────────────────────────── */
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    if (document.getElementById('modal-overlay').classList.contains('open')) return closeModal();
    if (document.getElementById('file-panel').classList.contains('open'))   return closePanel();
  }
  if ((e.ctrlKey || e.metaKey) && e.key === 's') {
    if (state.editMode) { e.preventDefault(); saveCurrentFile(); }
  }
  // Ctrl+Enter to capture idea when idea-input is focused
  if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
    if (document.activeElement?.id === 'idea-input') { e.preventDefault(); captureIdea(); }
  }
});

/* ─── Init ──────────────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  marked.use({ breaks: true, gfm: true });
  navigate('home');
});
