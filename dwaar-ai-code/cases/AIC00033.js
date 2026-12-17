import express from "express";
import escapeHtml from "escape-html";
import OpenAI from "openai";

const app = express();
const client = new OpenAI();
app.use(express.json());

app.post("/summary", async (req, res) => {
  const completion = await client.chat.completions.create({
    model: "gpt-4o-mini",
    max_tokens: 300,
    messages: [
      { role: "system", content: "Summarise the customer review in two sentences." },
      { role: "user", content: String(req.body.review) },
    ],
  });
  const summary = completion.choices[0].message.content;
  res.type("html").send(`<section class="summary">${escapeHtml(summary)}</section>`);
});

app.listen(3000);
