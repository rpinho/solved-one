const controls = document.getElementById("filters");
const search = document.getElementById("search");
const buttons = [...controls.querySelectorAll("[data-filter]")];
const entries = [...document.querySelectorAll("tr[data-family]")].map(row => ({
  row,
  text: ((row.id || row.dataset.slug || "") + " " + row.textContent).toLowerCase()
}));
const url = new URL(location.href);
let family = url.searchParams.get("family");
if (!buttons.some(button => button.dataset.filter === family)) family = "all";
search.value = url.searchParams.get("q") || "";

function filter() {
  const query = search.value.trim().toLowerCase();
  let count = 0;
  for (const {row, text} of entries) {
    row.hidden = (family !== "all" && row.dataset.family !== family) || !text.includes(query);
    if (!row.hidden) count++;
  }
  for (const button of buttons) {
    button.setAttribute("aria-pressed", String(button.dataset.filter === family));
  }
  const result = document.getElementById("result-count");
  const unit = result.dataset.unit || "problem";
  result.textContent = count + " " + unit + (count === 1 ? "" : "s");
  if (family === "all") url.searchParams.delete("family");
  else url.searchParams.set("family", family);
  if (query) url.searchParams.set("q", search.value);
  else url.searchParams.delete("q");
  history.replaceState(null, "", url);
}
for (const button of buttons) {
  button.addEventListener("click", () => { family = button.dataset.filter; filter(); });
}
search.addEventListener("input", filter);
controls.hidden = false;
filter();
