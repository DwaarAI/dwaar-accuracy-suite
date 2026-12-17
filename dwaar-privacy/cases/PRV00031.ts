import { Request, Response } from "express";
import { Customer } from "./models";

export async function saveCheckoutContact(req: Request, res: Response) {
  const customer = await Customer.findByPk(req.params.id);
  if (!customer) return res.status(404).end();
  res.cookie("customer_phone", customer.phoneNumber, { httpOnly: true, secure: true });
  res.redirect("/checkout/payment");
}
