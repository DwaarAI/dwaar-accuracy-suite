function formatPrice(amountCents, currency) {
  return `${(amountCents / 100).toFixed(2)} ${currency}`;
}

function receiptLine(item) {
  return `${item.name}: ${formatPrice(item.amountCents, item.currency, item.locale)}`;
}

module.exports = { receiptLine };
