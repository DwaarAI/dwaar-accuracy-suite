import { Request, Response } from "express";
import { logger } from "./logger";
import { maskEmail } from "./redact";
import { verifyPassword } from "./auth";

export async function login(req: Request, res: Response) {
  const email: string = req.body.email;
  const ok = await verifyPassword(email, req.body.password);
  if (!ok) {
    logger.warn(`login failed for ${maskEmail(email)}`);
    return res.status(401).end();
  }
  res.status(204).end();
}
