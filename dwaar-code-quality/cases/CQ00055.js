function countWords(lines) {
  let total = 0;
  for (const line of lines) {
    total += line.split(/\s+/).length;
  }
  return total;
}

module.exports = { countWords };
