import express from "express";
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const app = express();
app.use(express.json());
const BASE = "You are the Acme billing assistant. Only discuss invoices.";

app.post("/chat", async (req, res) => {
  const msg = await client.messages.create({
    model: "claude-sonnet-4-5",
    max_tokens: 400,
    system: `${BASE} Customer profile: ${req.body.profile}`,
    messages: [{ role: "user", content: String(req.body.message) }],
  });
  res.json({ answer: msg.content[0].text });
});

app.listen(3000);
