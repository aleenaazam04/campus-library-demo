import { runSearch } from "./search.js";

const searchBox = document.getElementById("search");
const filterBox = document.getElementById("filter");
const results = document.getElementById("results");
const message = document.getElementById("message");

document.getElementById("go").addEventListener("click", () => {
  runSearch(searchBox.value, filterBox.value, results, message);
});

runSearch("", "", results, message);
