document.querySelectorAll('[data-mono]').forEach(button => {
  button.addEventListener('click', () => {
    const enabled = document.body.classList.toggle('mono');
    button.setAttribute('aria-pressed', String(enabled));
    button.textContent = enabled ? 'Full-color view' : 'One-color view';
  });
});
document.querySelectorAll('[data-print]').forEach(button => {
  button.addEventListener('click', () => window.print());
});
