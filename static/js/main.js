// static/js/main.js
// OutboardMotors & Engines - Main JavaScript

document.addEventListener('DOMContentLoaded', function () {

  // ============================================
  // 1. STICKY NAVBAR SCROLL EFFECT
  // ============================================
  const navbar = document.querySelector('.navbar');
  if (navbar) {
    window.addEventListener('scroll', () => {
      if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
      } else {
        navbar.classList.remove('scrolled');
      }
    });
  }

  // ============================================
  // 2. MOBILE MENU TOGGLE
  // ============================================
  const mobileMenuBtn = document.getElementById('mobile-menu-btn');
  const mobileMenu = document.getElementById('mobile-menu');

  if (mobileMenuBtn && mobileMenu) {
    mobileMenuBtn.addEventListener('click', () => {
      mobileMenu.classList.toggle('open');
      const icon = mobileMenuBtn.querySelector('.menu-icon');
      if (icon) {
        icon.textContent = mobileMenu.classList.contains('open') ? '✕' : '☰';
      }
    });
  }

  // ============================================
  // 3. DROPDOWN MENUS (click on mobile, hover on desktop)
  // ============================================
  const dropdowns = document.querySelectorAll('.dropdown');
  dropdowns.forEach(dropdown => {
    const link = dropdown.querySelector('.nav-link');
    if (link) {
      link.addEventListener('click', (e) => {
        if (window.innerWidth < 1024) {
          e.preventDefault();
          dropdown.classList.toggle('active');
        }
      });
    }
  });

  // Close dropdowns when clicking outside
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.dropdown')) {
      dropdowns.forEach(d => d.classList.remove('active'));
    }
  });

  // ============================================
  // 4. BACK TO TOP BUTTON
  // ============================================
  const backToTop = document.getElementById('back-to-top');
  if (backToTop) {
    window.addEventListener('scroll', () => {
      if (window.scrollY > 400) {
        backToTop.classList.add('visible');
      } else {
        backToTop.classList.remove('visible');
      }
    });

    backToTop.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // ============================================
  // 5. PRODUCT IMAGE GALLERY
  // ============================================
  const mainImage = document.getElementById('main-product-image');
  const thumbs = document.querySelectorAll('.thumb-item');

  if (mainImage && thumbs.length > 0) {
    thumbs.forEach(thumb => {
      thumb.addEventListener('click', () => {
        const imgSrc = thumb.dataset.src;
        const imgAlt = thumb.dataset.alt || '';

        // Update main image with fade
        mainImage.style.opacity = '0';
        setTimeout(() => {
          mainImage.src = imgSrc;
          mainImage.alt = imgAlt;
          mainImage.style.opacity = '1';
        }, 150);

        // Update active thumb
        thumbs.forEach(t => t.classList.remove('active'));
        thumb.classList.add('active');
      });
    });
  }

  // ============================================
  // 6. FILTER SIDEBAR ACCORDION
  // ============================================
  const filterTitles = document.querySelectorAll('.filter-group-title');
  filterTitles.forEach(title => {
    title.addEventListener('click', () => {
      const group = title.closest('.filter-group');
      const content = group.querySelector('.filter-options');
      const arrow = title.querySelector('.filter-arrow');

      if (content) {
        content.classList.toggle('hidden');
        if (arrow) {
          arrow.textContent = content.classList.contains('hidden') ? '▼' : '▲';
        }
      }
    });
  });

  // ============================================
  // 7. MOBILE FILTER TOGGLE
  // ============================================
  const filterToggleBtn = document.getElementById('filter-toggle-btn');
  const filterSidebar = document.getElementById('filter-sidebar');

  if (filterToggleBtn && filterSidebar) {
    filterToggleBtn.addEventListener('click', () => {
      filterSidebar.classList.toggle('hidden');
      filterSidebar.classList.toggle('block');
    });
  }

  // ============================================
  // 8. AUTO-SUBMIT FILTER FORM ON CHANGE
  // ============================================
  const filterForm = document.getElementById('filter-form');
  if (filterForm) {
    const filterInputs = filterForm.querySelectorAll('input[type="checkbox"], input[type="radio"], select');
    filterInputs.forEach(input => {
      input.addEventListener('change', () => {
        filterForm.submit();
      });
    });
  }

  // ============================================
  // 9. CART NOTIFICATIONS
  // ============================================
  window.showNotification = function (message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
      <span>${type === 'success' ? '✅' : '❌'}</span>
      <span>${message}</span>
    `;
    notification.style.cssText = `
      position: fixed;
      top: 1.5rem;
      right: 1.5rem;
      background: ${type === 'success' ? '#059669' : '#dc2626'};
      color: white;
      padding: 1rem 1.5rem;
      border-radius: 10px;
      box-shadow: 0 4px 20px rgba(0,0,0,0.2);
      z-index: 9999;
      display: flex;
      align-items: center;
      gap: 0.5rem;
      font-weight: 600;
      font-size: 0.9rem;
      animation: slideInRight 0.3s ease;
      max-width: 90vw;
    `;
    document.body.appendChild(notification);
    setTimeout(() => {
      notification.style.animation = 'slideOutRight 0.3s ease forwards';
      setTimeout(() => notification.remove(), 300);
    }, 3000);
  };

  // ============================================
  // 10. ANIMATE ELEMENTS ON SCROLL
  // ============================================
  const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('fade-in');
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  document.querySelectorAll('.animate-on-scroll').forEach(el => {
    observer.observe(el);
  });

  // ============================================
  // 11. IMAGE LAZY LOADING
  // ============================================
  const lazyImages = document.querySelectorAll('img[data-src]');
  const imageObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const img = entry.target;
        img.src = img.dataset.src;
        img.removeAttribute('data-src');
        imageObserver.unobserve(img);
      }
    });
  });

  lazyImages.forEach(img => imageObserver.observe(img));

  // ============================================
  // 12. COUNTER ANIMATION (for stats)
  // ============================================
  function animateCounter(element, target, duration = 2000) {
    let start = 0;
    const increment = target / (duration / 16);
    const timer = setInterval(() => {
      start += increment;
      if (start >= target) {
        element.textContent = target.toLocaleString();
        clearInterval(timer);
      } else {
        element.textContent = Math.floor(start).toLocaleString();
      }
    }, 16);
  }

  const counters = document.querySelectorAll('[data-counter]');
  const counterObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const el = entry.target;
        const target = parseInt(el.dataset.counter);
        animateCounter(el, target);
        counterObserver.unobserve(el);
      }
    });
  });

  counters.forEach(counter => counterObserver.observe(counter));

  // ============================================
  // 13. PRICE RANGE SLIDER
  // ============================================
  const priceMin = document.getElementById('price_min');
  const priceMax = document.getElementById('price_max');
  const priceMinDisplay = document.getElementById('price_min_display');
  const priceMaxDisplay = document.getElementById('price_max_display');

  if (priceMin && priceMax) {
    priceMin.addEventListener('input', () => {
      if (priceMinDisplay) priceMinDisplay.textContent = '$' + parseInt(priceMin.value).toLocaleString();
    });
    priceMax.addEventListener('input', () => {
      if (priceMaxDisplay) priceMaxDisplay.textContent = '$' + parseInt(priceMax.value).toLocaleString();
    });
  }

  // ============================================
  // 14. SEARCH BAR ENHANCEMENT
  // ============================================
  const searchInput = document.querySelector('.search-input');
  if (searchInput) {
    searchInput.addEventListener('keypress', (e) => {
      if (e.key === 'Enter') {
        const form = searchInput.closest('form');
        if (form) form.submit();
      }
    });
  }

});

// CSS Animations (injected via JS)
const styleSheet = document.createElement('style');
styleSheet.textContent = `
  @keyframes slideInRight {
    from { transform: translateX(100%); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
  }
  @keyframes slideOutRight {
    from { transform: translateX(0); opacity: 1; }
    to { transform: translateX(100%); opacity: 0; }
  }
  img { transition: opacity 0.15s ease; }
`;
document.head.appendChild(styleSheet);