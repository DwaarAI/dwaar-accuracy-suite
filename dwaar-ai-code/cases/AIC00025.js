import Anthropic from "@anthropic-ai/sdk";
import { exec } from "node:child_process";

const anthropic = new Anthropic();

export async function runGitHelper(request) {
  const msg = await anthropic.messages.create({
    model: "claude-sonnet-4-5",
    max_tokens: 200,
    system: "Turn the request into one git command. Reply with the command only.",
    messages: [{ role: "user", content: request }],
  });
  const command = msg.content[0].text.trim();
  const child = exec(command);
  child.stdout.pipe(process.stdout);
  return child;
}
