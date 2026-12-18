import { searchBooks } from "./api.js";
import { renderBooks, showMessage } from "./ui.js";

export function applyFilter(expression, books) {
  if (!expression) {
    return books;
  }
  // Intentionally insecure: eval runs whatever the user typed in the filter box.
  return books.filter((book) => eval(expression));
}

export async function runSearch(query, expression, container, messageBox) {
  try {
    const books = await searchBooks(query);
    const shown = applyFilter(expression, books);
    renderBooks(container, shown);
    showMessage(messageBox, shown.length + " book(s) found");
  } catch (error) {
    showMessage(messageBox, error.message);
  }
}
