// ============================================
//   ONE EAST PALO ALTO — Shared Site Scripts
// ============================================

(function () {
  // Dark mode toggle (in-memory; persists per session via cookie fallback)
  function readCookie(name) {
    const m = document.cookie.match(new RegExp('(?:^|; )' + name + '=([^;]*)'));
    return m ? decodeURIComponent(m[1]) : null;
  }
  function writeCookie(name, value) {
    try { document.cookie = name + '=' + encodeURIComponent(value) + '; path=/; max-age=31536000; samesite=lax'; } catch (_) {}
  }
  const stored = readCookie('oepa-theme');
  const prefers = matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light';
  let d = stored || prefers;
  document.documentElement.setAttribute('data-theme', d);

  function setToggleIcon(t) {
    if (!t) return;
    t.setAttribute('aria-label', 'Switch to ' + (d === 'dark' ? 'light' : 'dark') + ' mode');
    t.innerHTML = d === 'dark'
      ? '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/></svg>'
      : '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
  }

  document.addEventListener('DOMContentLoaded', function () {
    const t = document.querySelector('[data-theme-toggle]');
    setToggleIcon(t);
    if (t) {
      t.addEventListener('click', function () {
        d = d === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', d);
        writeCookie('oepa-theme', d);
        setToggleIcon(t);
      });
    }

    // Mobile nav
    const mobileToggle = document.querySelector('.mobile-nav-toggle');
    const mobileNav = document.getElementById('mobile-nav');
    const mobileClose = document.querySelector('.mobile-nav-close');

    if (mobileToggle && mobileNav) {
      mobileToggle.addEventListener('click', function () {
        mobileNav.classList.add('is-open');
        mobileToggle.setAttribute('aria-expanded', 'true');
        document.body.style.overflow = 'hidden';
      });
    }

    function closeMobileNav() {
      if (!mobileNav) return;
      mobileNav.classList.remove('is-open');
      if (mobileToggle) mobileToggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }
    window.closeMobileNav = closeMobileNav;

    if (mobileClose) {
      mobileClose.addEventListener('click', closeMobileNav);
    }

    // Header scroll
    const header = document.querySelector('.site-header');
    if (header) {
      window.addEventListener('scroll', function () {
        if (window.scrollY > 50) {
          header.classList.add('site-header--scrolled');
        } else {
          header.classList.remove('site-header--scrolled');
        }
      }, { passive: true });
    }

    // Scroll reveal
    const reveals = document.querySelectorAll('.reveal, .reveal-children');
    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

      reveals.forEach(function (el) { observer.observe(el); });
    } else {
      reveals.forEach(function (el) { el.classList.add('is-visible'); });
    }

    // Counter animation
    const counters = document.querySelectorAll('.stat-number[data-count]');
    if (counters.length && 'IntersectionObserver' in window) {
      const counterObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            const el = entry.target;
            const target = parseInt(el.getAttribute('data-count'));
            const suffix = el.getAttribute('data-suffix') || '';
            const duration = 1500;
            const startTime = performance.now();
            function update(currentTime) {
              const elapsed = currentTime - startTime;
              const progress = Math.min(elapsed / duration, 1);
              const eased = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);
              const current = Math.floor(eased * target);
              el.textContent = current.toLocaleString() + suffix;
              if (progress < 1) {
                requestAnimationFrame(update);
              } else {
                el.textContent = target.toLocaleString() + suffix;
                el.classList.add('counted');
              }
            }
            requestAnimationFrame(update);
            counterObserver.unobserve(el);
          }
        });
      }, { threshold: 0.3 });
      counters.forEach(function (counter) { counterObserver.observe(counter); });
    }

    // Init Lucide icons if present
    if (window.lucide) { window.lucide.createIcons(); }

    // Contact form local handler (no backend)
    const form = document.querySelector('[data-contact-form]');
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        const status = form.querySelector('[data-form-status]');
        if (status) {
          status.textContent = 'Thank you. Your message has been received. We will respond within two business days.';
          status.style.color = 'var(--color-primary)';
        }
        form.reset();
      });
    }
  });
})();
