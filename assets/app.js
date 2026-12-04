(function () {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  if (document.body.classList.contains('home')) {
    const state = {q: '', diff: 'all', tag: '', page: 1, per: 24, data: []};
    const cards = $('#cards'), count = $('#count'), pageinfo = $('#pageinfo');
    const title = $('#catalog-title');

    function filtered() {
      const q = state.q.trim().toLowerCase();
      return state.data.filter(x => {
        if (state.diff !== 'all' && x.difficulty !== state.diff) return false;
        if (state.tag && !x.tags.includes(state.tag)) return false;
        if (!q) return true;
        return (x.id + ' ' + x.title + ' ' + x.category + ' ' + x.tags.join(' ') + ' ' + x.summary).toLowerCase().includes(q);
      });
    }
    function render() {
      const arr = filtered();
      const pages = Math.max(1, Math.ceil(arr.length / state.per));
      state.page = Math.min(state.page, pages);
      const start = (state.page - 1) * state.per;
      const part = arr.slice(start, start + state.per);
      count.textContent = arr.length.toLocaleString() + ' 篇';
      title.textContent = state.tag ? state.tag + ' · 题目索引' : (state.q ? '搜索结果' : '全部题目');
      cards.innerHTML = part.map(x => `
        <a class="card" href="${esc(x.url)}">
          <div class="card-top"><span class="card-id">${esc(x.id)}</span><span class="diff ${esc(x.difficulty)}">${esc(x.difficulty)}</span></div>
          <h3>${esc(x.title)}</h3>
          <p>${esc(x.summary)}</p>
          <div class="card-foot"><span>${esc(x.category)}${x.deep ? ' · <b>深读</b>' : ''}</span><span>${esc(x.tags.slice(0,2).join(' / '))}</span></div>
        </a>`).join('') || '<p style="grid-column:1/-1;color:#8a8172">没有匹配的题目。</p>';
      pageinfo.textContent = `${state.page} / ${pages}`;
      $('#prev').disabled = state.page <= 1;
      $('#next').disabled = state.page >= pages;
    }
    function bind() {
      $('#search').addEventListener('input', e => { state.q = e.target.value; state.page = 1; render(); });
      $$('.pill[data-diff]').forEach(b => b.addEventListener('click', () => {
        $$('.pill[data-diff]').forEach(x => x.classList.remove('active'));
        b.classList.add('active'); state.diff = b.dataset.diff; state.page = 1; render();
      }));
      $('#prev').addEventListener('click', () => { if (state.page > 1) { state.page--; render(); window.scrollTo({top: 420, behavior: 'smooth'}); } });
      $('#next').addEventListener('click', () => { state.page++; render(); window.scrollTo({top: 420, behavior: 'smooth'}); });
      document.addEventListener('keydown', e => { if (e.key === '/' && document.activeElement !== $('#search')) { e.preventDefault(); $('#search').focus(); } });
    }
    fetch('data/index.json').then(r => r.json()).then(async data => {
      state.data = data;
      const tagBox = $('#tag-filters');
      try {
        const counts = await fetch('data/tags.json').then(r => r.json());
        const top = Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 18);
        top.forEach(([t, n]) => {
          const b = document.createElement('button'); b.className = 'pill'; b.textContent = `${t} ${n}`;
          b.dataset.tag = t; b.addEventListener('click', () => {
            state.tag = state.tag === t ? '' : t; state.page = 1;
            $$('.pill[data-tag]').forEach(x => x.classList.toggle('active', x.dataset.tag === state.tag));
            render();
          });
          tagBox.appendChild(b);
        });
      } catch (e) {}
      const params = new URLSearchParams(location.search);
      if (params.get('tag')) state.tag = params.get('tag');
      if (state.tag) $$('.pill[data-tag]').forEach(x => x.classList.toggle('active', x.dataset.tag === state.tag));
      bind(); render();
    });
  }

  // Article pages: convert fenced mermaid blocks before mermaid boots.
  if (document.querySelector('pre code.language-mermaid')) {
    const nodes = [];
    $$('pre code.language-mermaid').forEach(code => {
      const div = document.createElement('div');
      div.className = 'mermaid';
      div.textContent = code.textContent;
      code.parentElement.replaceWith(div);
      nodes.push(div);
    });
    if (nodes.length) {
      const s = document.createElement('script');
      s.type = 'module';
      s.textContent = `import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs'; mermaid.initialize({startOnLoad:false,theme:'neutral'}); mermaid.run({nodes: document.querySelectorAll('.mermaid')});`;
      document.body.appendChild(s);
    }
  }
})();
