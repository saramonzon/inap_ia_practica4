document.documentElement.classList.add("js");

const searchInput = document.querySelector("#destination-search");
const searchItems = [...document.querySelectorAll("[data-search-item]")];
const noResults = document.querySelector("[data-no-results]");
const searchChips = [...document.querySelectorAll("[data-search-chip]")];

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
