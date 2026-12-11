(() => {
  const key = 'thatchers-rebrand-theme';
  let theme = 'dark';
  try { const saved = localStorage.getItem(key); if (saved === 'light' || saved === 'dark') theme = saved; } catch {}
  document.documentElement.dataset.theme = theme;
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.createElement('button');
    button.className = 'theme-toggle';
    button.type = 'button';
    function render(value) {
      document.documentElement.dataset.theme = value;
      button.textContent = value === 'dark' ? '☀ Light mode' : '☾ Dark mode';
      button.setAttribute('aria-label', `Switch to ${value === 'dark' ? 'light' : 'dark'} mode`);
    }
    render(theme);
    button.addEventListener('click', () => {
      theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      render(theme);
      try { localStorage.setItem(key, theme); } catch {}
    });
    window.addEventListener('storage', event => {
      if (event.key === key && ['light', 'dark'].includes(event.newValue)) render(event.newValue);
    });
    document.body.append(button);
  });
})();
