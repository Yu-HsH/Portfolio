(() => {
  const buttons = Array.from(document.querySelectorAll('[data-state]'));
  const diagram = document.getElementById('session-diagram');
  const rule = document.getElementById('input-rule');
  const result = document.getElementById('comparison-result');
  const states = {
    before: {rule:'원격 아바타의 제거가 공용 입력 액션까지 비활성화',status:'입력 중단',result:'남은 참가자들의 이동·시점 입력 정지'},
    after: {rule:'입력 권한이 있는 객체가, 자신이 켠 입력만 해제',status:'입력 유지',result:'남은 참가자들의 이동·시점 입력 유지'}
  };
  buttons.forEach(button => button.addEventListener('click', () => {
    const name = button.dataset.state;
    const value = states[name];
    if (!value) return;
    buttons.forEach(b => {const active = b === button; b.classList.toggle('selected', active); b.setAttribute('aria-pressed', String(active));});
    diagram.className = 'session-diagram ' + name;
    rule.textContent = value.rule;
    result.textContent = value.result;
    diagram.querySelectorAll('.peer-state').forEach(item => {item.textContent = value.status;});
  }));
  const dialog = document.getElementById('lightbox');
  const image = document.getElementById('lightbox-image');
  const caption = document.getElementById('lightbox-caption');
  let lastTrigger = null;
  document.querySelectorAll('[data-lightbox]').forEach(button => button.addEventListener('click', () => {
    lastTrigger = button;
    image.src = button.dataset.lightbox;
    image.alt = button.dataset.caption || '';
    caption.textContent = button.dataset.caption || '';
    dialog.showModal();
    document.body.classList.add('modal-open');
  }));
  const close = () => dialog.close();
  dialog.querySelector('.lightbox-close').addEventListener('click', close);
  dialog.addEventListener('click', event => {if (event.target === dialog) {const box = dialog.getBoundingClientRect(); if(event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) close();}});
  dialog.addEventListener('close', () => {document.body.classList.remove('modal-open'); if(lastTrigger) lastTrigger.focus({preventScroll:true});});

  const video = document.getElementById('attack-video');
  const observerVideo = document.getElementById('observer-attack-video');
  const attackVideos = [video, observerVideo].filter(Boolean);
  attackVideos.forEach(current => current.addEventListener('play', () => {
    attackVideos.forEach(other => {if (other !== current) other.pause();});
  }));
  if (observerVideo && 'IntersectionObserver' in window) {
    const observerVisibility = new IntersectionObserver(entries => {
      entries.forEach(entry => {if (!entry.isIntersecting) observerVideo.pause();});
    });
    observerVisibility.observe(observerVideo);
  }
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (video && !reducedMotion.matches && 'IntersectionObserver' in window) {
    let started = false;
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting && !started) {
          started = true;
          video.play().catch(() => {});
        } else if (!entry.isIntersecting && !video.paused) {
          video.pause();
        }
      }
    }, {threshold: .45});
    observer.observe(video);
    reducedMotion.addEventListener('change', event => {
      if (event.matches) {video.pause(); observer.disconnect();}
    });
  }
})();
