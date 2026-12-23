/* Rauma Interior — home page mockup interactions (static demo, no backend).
   Shared by designs/v1 and designs/v2: keep both copies identical. */
(() => {
  const body = document.body;

  /* Mobile menu */
  const toggles = document.querySelectorAll('[data-menu-toggle]');
  const setMenu = (open) => {
    const head = document.querySelector('.site-header');
    if (open && head) document.documentElement.style.setProperty('--nav-top', Math.max(0, head.getBoundingClientRect().bottom) + 'px');
    body.classList.toggle('menu-open', open);
    toggles.forEach((b) => b.setAttribute('aria-expanded', String(open)));
  };
  toggles.forEach((btn) => btn.addEventListener('click', () => setMenu(!body.classList.contains('menu-open'))));
  /* A tap outside the open menu panel (on the dimmed page) closes it */
  document.addEventListener('click', (e) => {
    if (body.classList.contains('menu-open') && !e.target.closest('.nav, [data-menu-toggle]')) setMenu(false);
  });
  document.querySelectorAll('.nav a[href^="#"]').forEach((a) => a.addEventListener('click', () => setMenu(false)));
  /* A click inside a dropdown closes it (otherwise the focused link keeps it open on desktop) */
  document.querySelectorAll('.nav-menu a').forEach((a) => a.addEventListener('click', () => {
    a.blur();
    const item = a.closest('.nav-item');
    item?.classList.remove('is-open');
    item?.querySelector('.nav-trigger')?.setAttribute('aria-expanded', 'false');
  }));
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    setMenu(false);
    document.querySelectorAll('.nav-item.is-open').forEach((i) => i.classList.remove('is-open'));
  });

  /* Dropdowns: hover/focus opens them on desktop (CSS); a tap toggles them (touch and mobile menu) */
  const items = document.querySelectorAll('.nav-item');
  document.querySelectorAll('.nav-trigger').forEach((btn) =>
    btn.addEventListener('click', () => {
      const item = btn.closest('.nav-item');
      const open = !item.classList.contains('is-open');
      items.forEach((i) => { i.classList.remove('is-open'); i.querySelector('.nav-trigger')?.setAttribute('aria-expanded', 'false'); });
      item.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', String(open));
    })
  );
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.nav-item')) items.forEach((i) => i.classList.remove('is-open'));
  });

  /* Scroll reveal: blocks marked [data-reveal] fade up as they enter the view (V1 uses it) */
  const reveals = document.querySelectorAll('[data-reveal]');
  if (reveals.length && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('has-reveal');
    const io = new IntersectionObserver((entries) => entries.forEach((en) => {
      if (!en.isIntersecting) return;
      en.target.classList.add('is-in');
      io.unobserve(en.target);
    }), { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
    reveals.forEach((el) => io.observe(el));
  }

  /* Header state once the page scrolls */
  const header = document.querySelector('.site-header');
  const onScroll = () => header && header.classList.toggle('is-scrolled', window.scrollY > 12);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* FAQ: keep one answer open at a time */
  const faqs = document.querySelectorAll('.faq details');
  faqs.forEach((d) => d.addEventListener('toggle', () => {
    if (d.open) faqs.forEach((o) => { if (o !== d) o.open = false; });
  }));

  /* Filter chips: [data-filter-group] > button[data-filter]; items carry data-cat="a b" */
  document.querySelectorAll('[data-filter-group]').forEach((group) => {
    const target = document.querySelector(group.dataset.filterGroup);
    if (!target) return;
    const chips = group.querySelectorAll('[data-filter]');
    chips.forEach((chip) => chip.addEventListener('click', () => {
      chips.forEach((c) => c.setAttribute('aria-pressed', String(c === chip)));
      const f = chip.dataset.filter;
      target.querySelectorAll('[data-cat]').forEach((el) => {
        el.classList.toggle('is-hidden', f !== 'all' && !el.dataset.cat.split(' ').includes(f));
      });
      target.classList.toggle('is-filtered', f !== 'all');
    }));
  });

  /* Tabs: [data-tabs] with role="tab" buttons pointing at panels via aria-controls */
  document.querySelectorAll('[data-tabs]').forEach((wrap) => {
    const tabs = wrap.querySelectorAll('[role="tab"]');
    tabs.forEach((tab) => tab.addEventListener('click', () => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        const panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
    }));
  });

  /* Horizontal scrollers: [data-scroller] holds the track; buttons [data-scroll="-1|1"] move it by one card */
  document.querySelectorAll('[data-scroller]').forEach((wrap) => {
    const track = wrap.querySelector('.scroller');
    if (!track) return;
    wrap.querySelectorAll('[data-scroll]').forEach((btn) => btn.addEventListener('click', () => {
      const card = track.querySelector(':scope > :not(.is-hidden)');
      const step = card ? card.getBoundingClientRect().width + 20 : track.clientWidth * 0.8;
      track.scrollBy({ left: step * Number(btn.dataset.scroll), behavior: 'smooth' });
    }));
  });

  /* Time-slot chips: single choice, mirrored into a hidden input */
  document.querySelectorAll('[data-slots]').forEach((group) => {
    const input = group.querySelector('input[type="hidden"]');
    const chips = group.querySelectorAll('button[data-slot]');
    chips.forEach((chip) => chip.addEventListener('click', () => {
      chips.forEach((c) => c.setAttribute('aria-pressed', String(c === chip)));
      if (input) input.value = chip.dataset.slot;
    }));
  });

  /* Date fields: no past dates */
  const today = new Date();
  const iso = new Date(today.getTime() - today.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  document.querySelectorAll('input[type="date"]').forEach((d) => { d.min = iso; });

  /* Demo forms: validate, then show the thank-you state (nothing is sent) */
  document.querySelectorAll('form[data-demo-form]').forEach((form) =>
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      form.classList.add('is-sent');
      const done = form.querySelector('[data-success]');
      if (done) { done.hidden = false; done.focus?.(); }
    })
  );

  /* Toast: links to pages not built yet, and demo-only buttons */
  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.setAttribute('role', 'status');
  toast.setAttribute('aria-live', 'polite');
  body.appendChild(toast);
  let timer;
  const note = (text) => {
    toast.textContent = text;
    toast.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(() => toast.classList.remove('show'), 2800);
  };
  document.addEventListener('click', (e) => {
    const page = e.target.closest('a[data-page]');
    if (page) {
      e.preventDefault();
      setMenu(false);
      note('This page comes next: ' + page.dataset.page);
      return;
    }
    const demo = e.target.closest('[data-demo]');
    if (demo) {
      e.preventDefault();
      note(demo.dataset.demo);
    }
  });

  /* Respect reduced motion for background video */
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('video[autoplay]').forEach((v) => { v.removeAttribute('autoplay'); v.pause(); });
  }
})();
