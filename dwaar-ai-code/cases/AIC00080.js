import OpenAI from "openai";

const client = new OpenAI();
const FORMATTERS = {
  currency: (row) => `${row.amount.toFixed(2)} ${row.currency}`,
  date: (row) => new Date(row.ts).toISOString().slice(0, 10),
  plain: (row) => String(row.value),
};

export async function makeFormatter(spec) {
  const completion = await client.chat.completions.create({
    model: "gpt-4o-mini",
    max_tokens: 300,
    messages: [
      { role: "system", content: "Reply with one word: currency, date or plain." },
      { role: "user", content: spec },
    ],
  });
  const answer = completion.choices[0].message.content.trim();
  return FORMATTERS[answer] ?? FORMATTERS.plain;
}
