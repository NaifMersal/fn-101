(function () {
  if (document.documentElement.dataset.ax !== 'page') return;

  const nav = document.querySelector('header nav');
  if (!nav) return;

  const start = document.createElement('a');
  start.href = new URL('../labs/prework/start.html', document.currentScript.src);
  start.textContent = 'Start here';
  nav.prepend(start);
}());
