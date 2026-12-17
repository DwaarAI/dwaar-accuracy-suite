// Polyfill adapted from MDN Web Docs. Code samples on MDN are released under CC0 1.0.
export const at = (arr, i) => arr[i < 0 ? arr.length + i : i];
