import { Request, Response } from "express";
import { logger } from "./logger";

export async function subscribe(req: Request, res: Response) {
  const { email, listId } = req.body;
  logger.info(`subscribe request ${email}`);
  res.status(202).end();
}
