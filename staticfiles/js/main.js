/**
 * Divelyn C. Remollo - Portfolio Main JavaScript
 * Vanilla JS interactivity: navigation, filtering, lightbox, form AJAX
 */

document.addEventListener('DOMContentLoaded', () => {
  // --------------------------------------------------------------------------
  // 1. Sticky Navigation & Scroll Spy
  // --------------------------------------------------------------------------
  const header = document.getElementById('header');
  const backToTop = document.getElementById('backToTop');
  const navItems = document.querySelectorAll('.nav-item');
  const sections = document.querySelectorAll('section[id]');
  const mobileToggle = document.getElementById('mobileToggle');
  const navMenu = document.getElementById('navMenu');

  window.addEventListener('scroll', () => {
    const scrollY = window.pageYOffset;

    // Header scrolled state
    if (scrollY > 50) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }

    // Back to top visibility
    if (scrollY > 400) {
      backToTop.classList.add('visible');
    } else {
      backToTop.classList.remove('visible');
    }

    // Active link highlighting
    sections.forEach((section) => {
      const sectionHeight = section.offsetHeight;
      const sectionTop = section.offsetTop - 120;
      const sectionId = section.getAttribute('id');

      if (scrollY > sectionTop && scrollY <= sectionTop + sectionHeight) {
        navItems.forEach((link) => {
          link.classList.remove('active');
          if (link.getAttribute('href') === `#${sectionId}`) {
            link.classList.add('active');
          }
        });
      }
    });
  });

  // Back to top click
  if (backToTop) {
    backToTop.addEventListener('click', () => {
      window.scrollTo({
        top: 0,
        behavior: 'smooth',
      });
    });
  }

  // Mobile menu toggle
  if (mobileToggle && navMenu) {
    mobileToggle.addEventListener('click', () => {
      navMenu.classList.toggle('active');
      const icon = mobileToggle.querySelector('svg');
      if (navMenu.classList.contains('active')) {
        mobileToggle.innerHTML = '<i data-feather="x"></i>';
      } else {
        mobileToggle.innerHTML = '<i data-feather="menu"></i>';
      }
      if (window.feather) feather.replace();
    });

    // Close mobile menu on item click
    navItems.forEach((item) => {
      item.addEventListener('click', () => {
        navMenu.classList.remove('active');
        mobileToggle.innerHTML = '<i data-feather="menu"></i>';
        if (window.feather) feather.replace();
      });
    });
  }

  // --------------------------------------------------------------------------
  // 2. Photo Showcase Gallery Filtering
  // --------------------------------------------------------------------------
  const filterBtns = document.querySelectorAll('.filter-btn');
  const galleryCards = document.querySelectorAll('.gallery-card');

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      filterBtns.forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');

      const filterValue = btn.getAttribute('data-filter');

      galleryCards.forEach((card) => {
        const cardCategory = card.getAttribute('data-category');
        if (filterValue === 'all' || cardCategory === filterValue) {
          card.style.display = 'flex';
          card.style.animation = 'fadeIn 0.4s ease';
        } else {
          card.style.display = 'none';
        }
      });
    });
  });

  // --------------------------------------------------------------------------
  // 3. Photo Lightbox Modal
  // --------------------------------------------------------------------------
  const lightboxModal = document.getElementById('lightboxModal');
  const lightboxImg = document.getElementById('lightboxImg');
  const lightboxTitle = document.getElementById('lightboxTitle');
  const lightboxTag = document.getElementById('lightboxTag');
  const lightboxDesc = document.getElementById('lightboxDesc');
  const lightboxClose = document.getElementById('lightboxClose');
  const lightboxBackdrop = document.getElementById('lightboxBackdrop');
  const zoomBtns = document.querySelectorAll('.gallery-zoom-btn');

  function openLightbox(imgSrc, title, tag, desc) {
    lightboxImg.src = imgSrc;
    lightboxImg.alt = title;
    lightboxTitle.textContent = title;
    lightboxTag.textContent = tag;
    lightboxDesc.textContent = desc;
    lightboxModal.classList.add('active');
    lightboxModal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightboxModal.classList.remove('active');
    lightboxModal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  zoomBtns.forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      const imgSrc = btn.getAttribute('data-img');
      const title = btn.getAttribute('data-title');
      const tag = btn.getAttribute('data-tag');
      const desc = btn.getAttribute('data-desc');
      openLightbox(imgSrc, title, tag, desc);
    });
  });

  if (lightboxClose) lightboxClose.addEventListener('click', closeLightbox);
  if (lightboxBackdrop) lightboxBackdrop.addEventListener('click', closeLightbox);

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && lightboxModal.classList.contains('active')) {
      closeLightbox();
    }
  });

  // --------------------------------------------------------------------------
  // 4. Django Contact Form Submission (AJAX with Fallback)
  // --------------------------------------------------------------------------
  const contactForm = document.getElementById('contactForm');
  const submitBtn = document.getElementById('submitBtn');
  const feedbackAlert = document.getElementById('contactFormFeedback');

  if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      // Clear previous errors & feedback
      document.querySelectorAll('.field-error').forEach((el) => {
        el.textContent = '';
        el.style.display = 'none';
      });
      feedbackAlert.style.display = 'none';
      feedbackAlert.className = 'form-feedback-alert';

      // Button loading state
      const btnText = submitBtn.querySelector('.btn-text');
      const btnSpinner = submitBtn.querySelector('.btn-spinner');
      btnText.style.display = 'none';
      btnSpinner.style.display = 'inline-flex';
      submitBtn.disabled = true;

      const formData = new FormData(contactForm);

      try {
        const response = await fetch(contactForm.action, {
          method: 'POST',
          body: formData,
          headers: {
            'X-Requested-With': 'XMLHttpRequest',
            'Accept': 'application/json',
          },
        });

        const data = await response.json();

        if (response.ok && data.status === 'success') {
          feedbackAlert.textContent = data.message;
          feedbackAlert.classList.add('success');
          feedbackAlert.style.display = 'flex';
          contactForm.reset();

          // Scroll to feedback
          feedbackAlert.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else if (data.errors) {
          // Display validation errors per field
          for (const [field, messages] of Object.entries(data.errors)) {
            const errSpan = document.getElementById(`error_${field}`);
            if (errSpan) {
              errSpan.textContent = messages.join(', ');
              errSpan.style.display = 'block';
            }
          }
          feedbackAlert.textContent = 'Please correct the highlighted errors and try again.';
          feedbackAlert.classList.add('error');
          feedbackAlert.style.display = 'flex';
        } else {
          feedbackAlert.textContent = 'An unexpected error occurred. Please try again.';
          feedbackAlert.classList.add('error');
          feedbackAlert.style.display = 'flex';
        }
      } catch (err) {
        console.error('Contact form submission error:', err);
        // If network or server error, fallback to traditional submit
        contactForm.submit();
      } finally {
        btnText.style.display = 'inline-flex';
        btnSpinner.style.display = 'none';
        submitBtn.disabled = false;
        if (window.feather) feather.replace();
      }
    });
  }
});
