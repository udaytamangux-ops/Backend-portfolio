const themeButton = document.querySelector('.theme-toggle');
const root = document.documentElement;
const hero = document.querySelector('#hero');
const ring = document.querySelector('.cursor-ring');

const savedTheme = localStorage.getItem('uday-theme');
if (savedTheme) {
  root.setAttribute('data-theme', savedTheme);
  themeButton.textContent = savedTheme === 'light' ? 'Dark' : 'Light';
}

themeButton.addEventListener('click', () => {
  const isDark = root.getAttribute('data-theme') !== 'light';
  const nextTheme = isDark ? 'light' : 'dark';
  root.setAttribute('data-theme', nextTheme);
  localStorage.setItem('uday-theme', nextTheme);
  themeButton.textContent = nextTheme === 'light' ? 'Dark' : 'Light';
});

hero.addEventListener('mousemove', (event) => {
  const rect = hero.getBoundingClientRect();
  ring.style.left = `${event.clientX - rect.left}px`;
  ring.style.top = `${event.clientY - rect.top}px`;
});

hero.addEventListener('mouseleave', () => {
  ring.style.opacity = '0';
});

hero.addEventListener('mouseenter', () => {
  ring.style.opacity = '0.95';
});
