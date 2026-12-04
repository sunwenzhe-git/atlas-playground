document.querySelector('[data-testid=home-feedback-submit]').addEventListener('click', function () {
  document.querySelector('[data-testid=home-feedback-confirm]').hidden = false;
});

document.querySelector('[data-testid=home-theme-btn]').addEventListener('click', function () {
  var root = document.documentElement;
  root.classList.toggle('dark');
  var theme = root.classList.contains('dark') ? 'dark' : 'light';
  document.querySelector('[data-testid=home-footer]').setAttribute('data-theme', theme);
});
