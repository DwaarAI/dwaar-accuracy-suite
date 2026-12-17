async function findContact(customer) {
  const res = await fetch(`https://crm.example.com/api/contacts?email=${customer.email}`);
  if (!res.ok) throw new Error(`crm lookup failed: ${res.status}`);
  return res.json();
}

module.exports = { findContact };
