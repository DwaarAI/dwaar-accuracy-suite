import { Request, Response } from "express";
import { Customer } from "./models";

export async function saveCheckoutContact(req: Request, res: Response) {
  const customer = await Customer.findByPk(req.params.id);
  if (!customer) return res.status(404).end();
  res.cookie("customer_ref", String(customer.id), { httpOnly: true, secure: true });
  res.redirect("/checkout/payment");
}
