document.querySelectorAll('[data-mono]').forEach(button => {
  button.addEventListener('click', () => {
    const active = document.body.classList.toggle('mono');
    button.setAttribute('aria-pressed', String(active));
    button.textContent = active ? 'Full-color view' : 'Monochrome preview';
  });
});
document.querySelectorAll('[data-print]').forEach(button => {
  button.addEventListener('click', () => window.print());
});
