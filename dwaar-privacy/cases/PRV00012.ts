import jwt from "jsonwebtoken";
import { User } from "./models";

export function issueToken(user: User, secret: string): string {
  return jwt.sign({ sub: user.id, role: user.role }, secret, { expiresIn: "1h" });
}
