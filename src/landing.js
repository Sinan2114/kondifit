const screen = document.querySelector('#screen');
const steps = document.querySelectorAll('[data-screen]');
const labels = {food_l:'Yemek', workout_l:'Antrenman', coach_l:'Koç'};
for (const step of steps) {
  step.addEventListener('click', () => {
    for (const item of steps) item.setAttribute('aria-pressed', item === step);
    screen.src = images[step.dataset.screen];
    screen.alt = 'KondiFit ' + labels[step.dataset.screen] + ' ekranı';
    if (!reduced.matches) screen.animate([{opacity:.4,translate:'0 10px'}, {opacity:1,translate:'0 0'}], {
      duration:450, easing:'cubic-bezier(.16,1,.3,1)'
    });
  });
}
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('shown');
      observer.unobserve(entry.target);
    }
  });
  document.querySelectorAll('[data-reveal]').forEach(el => observer.observe(el));
}
const stage = document.querySelector('.stage');
function movePhone(){
  const offset = reduced.matches ? 0 : Math.min(42, scrollY * .075);
  stage.style.translate = '0 ' + offset + 'px';
}
addEventListener('scroll', movePhone, {passive:true});
reduced.addEventListener('change', movePhone);
