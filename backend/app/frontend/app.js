(function(){
  const status = document.getElementById('status');
  const loadBtn = document.getElementById('load');
  const demoBtn = document.getElementById('demo');
  const playBtn = document.getElementById('play');
  const pauseBtn = document.getElementById('pause');
  const yearEl = document.getElementById('year');
  const roundEl = document.getElementById('round');
  const sessionEl = document.getElementById('session');
  const frameIndexEl = document.getElementById('frameIndex');
  const frameCountEl = document.getElementById('frameCount');
  const frameTimeEl = document.getElementById('frameTime');
  const framePreviewEl = document.getElementById('framePreview');

  let frames = [];
  let idx = 0;
  let timer = null;
  let fps = 25;

  function setStatus(s){ status.innerText = 'Status: ' + s }

  function render(){
    if(!frames.length){
      frameIndexEl.innerText = '-';
      frameCountEl.innerText = '0';
      frameTimeEl.innerText = '-';
      framePreviewEl.innerText = 'No frame loaded';
      return;
    }
    frameIndexEl.innerText = idx + 1;
    frameCountEl.innerText = frames.length;
    const f = frames[idx];
    frameTimeEl.innerText = f.t;
    framePreviewEl.innerText = JSON.stringify(f.drivers ? Object.entries(f.drivers).slice(0,5) : f, null, 2);
  }

  async function loadReplay(params){
    setStatus('loading...');
    let url = '/api/replay';
    if(params){
      const qs = new URLSearchParams(params);
      url += '?' + qs.toString();
    }
    const res = await fetch(url);
    if(!res.ok){
      setStatus('error: ' + res.statusText);
      return;
    }
    const payload = await res.json();
    frames = payload.frames || [];
    idx = 0;
    setStatus('loaded ' + frames.length + ' frames');
    render();
  }

  loadBtn.addEventListener('click', () => {
    const y = yearEl.value ? Number(yearEl.value) : null;
    const r = roundEl.value ? Number(roundEl.value) : null;
    const s = sessionEl.value || 'R';
    loadReplay({ year: y, round: r, session: s });
  });

  demoBtn.addEventListener('click', () => {
    loadReplay();
  });

  playBtn.addEventListener('click', () => {
    if(timer) return;
    timer = setInterval(() => {
      idx = (idx + 1) % frames.length;
      render();
    }, 1000 / fps);
    setStatus('playing');
  });

  pauseBtn.addEventListener('click', () => {
    if(timer) clearInterval(timer);
    timer = null;
    setStatus('paused');
  });

  // Auto-load demo on open
  loadReplay();
})();