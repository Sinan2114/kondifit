// KondiFit guide: hotspot <-> step sync, section nav highlight, search
{
  // 1. Hotspots: tapping a numbered dot highlights its explanation, and back
  for (const tour of document.querySelectorAll(".tour")) {
    const dots = [...tour.querySelectorAll(".hs")];
    const steps = [...tour.querySelectorAll(".steps li")];
    const pick = (i, scroll) => {
      dots.forEach((d, j) => d.classList.toggle("on", j === i));
      steps.forEach((s, j) => s.classList.toggle("on", j === i));
      if (scroll && steps[i] && innerWidth <= 820) steps[i].scrollIntoView({ block: "nearest", behavior: "smooth" });
    };
    dots.forEach((d, i) => {
      d.setAttribute("aria-label", "Açıklama " + (i + 1) + ": " + (steps[i]?.querySelector("b")?.textContent || ""));
      d.addEventListener("click", () => pick(i, true));
    });
    steps.forEach((s, i) => {
      s.tabIndex = 0;
      s.addEventListener("click", () => pick(i, false));
      s.addEventListener("mouseenter", () => pick(i, false));
      s.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(i, false); } });
    });
  }

  // 2. Section nav: mark the section on screen
  const links = [...document.querySelectorAll(".gnav a")];
  const secs = links.map(a => document.querySelector(a.getAttribute("href"))).filter(Boolean);
  if (secs.length) {
    const io = new IntersectionObserver(entries => {
      for (const e of entries) if (e.isIntersecting) {
        links.forEach(a => {
          const on = a.getAttribute("href") === "#" + e.target.id;
          a.classList.toggle("on", on);
          if (on) a.scrollIntoView({ inline: "center", block: "nearest" });
        });
      }
    }, { rootMargin: "-45% 0px -50% 0px" });
    secs.forEach(s => io.observe(s));
  }

  // 3. Search: every question, step and card becomes a result
  const q = document.getElementById("q"), out = document.getElementById("results");
  if (q && out) {
    const norm = s => s.toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i");
    const esc = s => s.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    const items = [];
    for (const sec of document.querySelectorAll(".gsec")) {
      const title = sec.querySelector("h2")?.textContent || "";
      sec.querySelectorAll("details").forEach(d => items.push({ sec, el: d, head: d.querySelector("summary").textContent, body: d.textContent, title }));
      sec.querySelectorAll(".steps li").forEach(li => items.push({ sec, el: li, head: li.querySelector("b").textContent, body: li.textContent, title }));
      sec.querySelectorAll(".card").forEach(c => items.push({ sec, el: c, head: c.querySelector("h3")?.textContent || title, body: c.textContent, title }));
    }
    const run = () => {
      const words = norm(q.value.trim()).split(/\s+/).filter(w => w.length > 1);
      if (!words.length) { out.innerHTML = ""; return; }
      const hits = items.map(it => {
        const h = norm(it.head), b = norm(it.body);
        if (!words.every(w => b.includes(w) || h.includes(w))) return null;
        return { it, score: words.filter(w => h.includes(w)).length };
      }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 6);
      out.innerHTML = hits.length
        ? hits.map((h, i) => `<a href="#${h.it.sec.id}" data-i="${items.indexOf(h.it)}">${esc(h.it.head)}<small>${esc(h.it.title)}</small></a>`).join("")
        : `<p>Sonuç yok. <a href="destek.html" style="display:inline;background:none;padding:0;color:#d6aa62">Destek sayfasına bak</a> ya da bize yaz.</p>`;
    };
    q.addEventListener("input", run);
    out.addEventListener("click", e => {
      const a = e.target.closest("a[data-i]"); if (!a) return;
      e.preventDefault();
      const it = items[+a.dataset.i];
      if (it.el.tagName === "DETAILS") it.el.open = true;
      if (it.el.tagName === "LI") it.el.click();
      it.el.scrollIntoView({ block: "center", behavior: "smooth" });
      it.el.animate?.([{ outline: "2px solid #d6aa62" }, { outline: "2px solid transparent" }], { duration: 1800 });
      history.replaceState(null, "", "#" + it.sec.id);
    });
  }
}
