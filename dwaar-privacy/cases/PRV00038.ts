import jwt from "jsonwebtoken";
import { User } from "./models";

export function issueToken(user: User, secret: string): string {
  return jwt.sign({ sub: user.id, dateOfBirth: user.dateOfBirth }, secret, { expiresIn: "1h" });
}
