export function renderBooks(container, books) {
  // Intentionally insecure: book titles are written into the page as raw HTML.
  container.innerHTML = books
    .map((book) => "<li>" + book.title + " by " + book.author + " (" + book.year + ")</li>")
    .join("");
}

export function showMessage(element, text) {
  element.textContent = text;
}

export function showBanner(html) {
  // Intentionally insecure: writes unchecked HTML into the document.
  document.write(html);
}
