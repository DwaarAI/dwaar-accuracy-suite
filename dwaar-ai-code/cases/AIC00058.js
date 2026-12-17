import OpenAI from "openai";

const client = new OpenAI();

export async function makeFormatter(spec) {
  const completion = await client.chat.completions.create({
    model: "gpt-4o-mini",
    max_tokens: 300,
    messages: [
      { role: "system", content: "Write the body of a JavaScript function that formats a row object. Code only." },
      { role: "user", content: spec },
    ],
  });
  const answer = completion.choices[0].message.content.trim();
  return new Function(answer);
}
