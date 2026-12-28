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
  stage.style.setProperty('--depth', offset + 'px');
}
addEventListener('scroll', movePhone, {passive:true});
reduced.addEventListener('change', movePhone);
