document.documentElement.classList.add("js");

const searchInput = document.querySelector("#destination-search");
const searchItems = [...document.querySelectorAll("[data-search-item]")];
const noResults = document.querySelector("[data-no-results]");
const searchChips = [...document.querySelectorAll("[data-search-chip]")];
const navDropdown = document.querySelector("[data-nav-dropdown]");
const navToggle = document.querySelector("[data-nav-toggle]");
const navMenu = document.querySelector("[data-nav-menu]");

if (searchInput && searchItems.length) {
  const updateResults = () => {
    const term = searchInput.value.trim().toLowerCase();
    let visibleCount = 0;

    searchItems.forEach((item) => {
      const text = item.dataset.searchText || "";
      const match = !term || text.includes(term);
      item.hidden = !match;
      if (match) visibleCount += 1;
    });

    if (noResults) {
      noResults.hidden = visibleCount !== 0;
    }
  };

  searchInput.addEventListener("input", updateResults);
  searchChips.forEach((chip) => {
    chip.addEventListener("click", () => {
      searchInput.value = chip.dataset.searchChip || "";
      updateResults();
      searchInput.focus();
    });
  });
  updateResults();
}

if (navDropdown && navToggle && navMenu) {
  const closeMenu = () => {
    navDropdown.classList.remove("is-open");
    navToggle.setAttribute("aria-expanded", "false");
  };

  const openMenu = () => {
    navDropdown.classList.add("is-open");
    navToggle.setAttribute("aria-expanded", "true");
  };

  navToggle.addEventListener("click", () => {
    const isOpen = navDropdown.classList.contains("is-open");
    if (isOpen) closeMenu();
    else openMenu();
  });

  document.addEventListener("click", (event) => {
    if (!navDropdown.contains(event.target)) {
      closeMenu();
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      closeMenu();
    }
  });
}
