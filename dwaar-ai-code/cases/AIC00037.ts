import express from "express";
import OpenAI from "openai";

const client = new OpenAI();

const app = express();
app.use(express.json());
const BASE = "You are the Acme billing assistant. Only discuss invoices.";

app.post("/chat", async (req, res) => {
  const completion = await client.chat.completions.create({
    model: "gpt-4o-mini",
    max_tokens: 400,
    messages: [
      { role: "system", content: BASE },
      { role: "user", content: `Customer profile: ${req.body.profile}\n\n${req.body.message}` },
    ],
  });
  res.json({ answer: completion.choices[0].message.content });
});

app.listen(3000);
