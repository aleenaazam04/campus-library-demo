const BASE_URL = "/api";

export async function getJSON(path) {
  const response = await fetch(BASE_URL + path);
  if (!response.ok) {
    throw new Error("Request failed with status " + response.status);
  }
  return response.json();
}

export function searchBooks(query) {
  return getJSON("/books?q=" + encodeURIComponent(query));
}

export function getBook(id) {
  return getJSON("/books/" + id);
}
