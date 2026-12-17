import OpenAI from "openai";

const client = new OpenAI();

export async function buildChartConfig(description) {
  const completion = await client.chat.completions.create({
    model: "gpt-4o-mini",
    max_tokens: 400,
    messages: [
      { role: "system", content: "Return a Chart.js config object as JSON." },
      { role: "user", content: description },
    ],
  });
  const text = completion.choices[0].message.content;
  return eval("(" + text + ")");
}
