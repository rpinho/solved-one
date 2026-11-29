const handle = document.getElementById("handle-filter");
const table = document.querySelector(".holders");
if (table) {
  const body = table.tBodies[0];
  const rows = [...body.rows];
  const count = document.getElementById("holder-count");
  function filter() {
    const query = handle.value.trim().toLowerCase();
    let n = 0;
    for (const row of rows) {
      row.hidden = !row.dataset.handle.includes(query);
      if (!row.hidden) n++;
    }
    count.textContent = n + (n === 1 ? " holder" : " holders");
  }
  handle.addEventListener("input", filter);
  document.getElementById("handle-search").hidden = false;
  filter();
  for (const button of table.querySelectorAll("thead button")) {
    const header = button.closest("th");
    button.addEventListener("click", () => {
      const previous = header.getAttribute("aria-sort");
      const dir = previous ? (previous === "ascending" ? -1 : 1) : Number(button.dataset.direction);
      for (const th of table.tHead.rows[0].cells) th.removeAttribute("aria-sort");
      header.setAttribute("aria-sort", dir === 1 ? "ascending" : "descending");
      const key = row => row.cells[header.cellIndex].dataset.sort;
      rows.sort((a, b) => {
        const diff = button.dataset.type === "text" ? key(a).localeCompare(key(b)) : Number(key(a)) - Number(key(b));
        return dir * diff || Number(a.dataset.order) - Number(b.dataset.order);
      });
      body.append(...rows);
    });
  }
}
