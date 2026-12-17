import Anthropic from "@anthropic-ai/sdk";
import { execFile } from "node:child_process";

const anthropic = new Anthropic();
const COMMANDS = { status: ["status", "--short"], log: ["log", "--oneline", "-n", "20"], branches: ["branch", "--list"] };

export async function runGitHelper(request) {
  const msg = await anthropic.messages.create({
    model: "claude-sonnet-4-5",
    max_tokens: 20,
    system: "Reply with one word: status, log or branches.",
    messages: [{ role: "user", content: request }],
  });
  const choice = msg.content[0].text.trim().toLowerCase();
  if (!(choice in COMMANDS)) throw new Error("unsupported request");
  const child = execFile("git", COMMANDS[choice]);
  child.stdout.pipe(process.stdout);
  return child;
}
