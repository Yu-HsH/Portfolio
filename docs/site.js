const toggle = document.querySelector('.nav-toggle');
const nav = document.querySelector('.nav');
toggle?.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(open));
  toggle.textContent = open ? '닫기' : '메뉴';
});
nav?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
  nav.classList.remove('open');
  toggle?.setAttribute('aria-expanded', 'false');
  if(toggle) toggle.textContent = '메뉴';
}));
const dialog = document.querySelector('#lightbox');
document.querySelectorAll('[data-zoom]').forEach(button => button.addEventListener('click', () => {
  const img = dialog.querySelector('img');
  img.src = button.dataset.zoom;
  img.alt = button.dataset.caption || button.querySelector('img')?.alt || '';
  dialog.querySelector('p').textContent = img.alt;
  dialog.showModal();
}));
dialog?.querySelector('.close')?.addEventListener('click', () => dialog.close());
dialog?.addEventListener('click', event => {
  if(event.target === dialog){
    const rect = dialog.getBoundingClientRect();
    if(event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  }
});
