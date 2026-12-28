/* AsenathiCodes homepage interactions */
(() => {
  const menuToggle = document.querySelector('#menuToggle');
  const siteNav = document.querySelector('#siteNav');
  if (menuToggle && siteNav) {
    menuToggle.addEventListener('click', () => {
      const isOpen = siteNav.classList.toggle('open');
      menuToggle.setAttribute('aria-expanded', String(isOpen));
    });
    siteNav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      siteNav.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    }));
  }

  const filterButtons = [...document.querySelectorAll('.filter')];
  const projectCards = [...document.querySelectorAll('.card')];
  const searchInput = document.querySelector('#projectSearch');
  const searchMessage = document.querySelector('#searchMessage');
  let activeFilter = 'all';

  function updateProjects() {
    const term = (searchInput?.value || '').trim().toLowerCase();
    let visible = 0;
    projectCards.forEach(card => {
      const categoryMatch = activeFilter === 'all' || card.dataset.category === activeFilter;
      const textMatch = !term || card.textContent.toLowerCase().includes(term);
      const show = categoryMatch && textMatch;
      card.hidden = !show;
      if (show) visible++;
    });
    if (searchMessage) {
      searchMessage.textContent = visible === 0
        ? 'No projects match that search. Try another word.'
        : `Showing ${visible} of ${projectCards.length} projects.`;
    }
  }

  filterButtons.forEach(button => button.addEventListener('click', () => {
    activeFilter = button.dataset.filter || 'all';
    filterButtons.forEach(item => {
      const active = item === button;
      item.classList.toggle('active', active);
      item.setAttribute('aria-pressed', String(active));
    });
    updateProjects();
  }));
  searchInput?.addEventListener('input', updateProjects);

  const year = document.querySelector('#year');
  if (year) year.textContent = new Date().getFullYear();
})();
