class SubscriptionRenewer
  def call(customer)
    plan = customer.subscription&.plan
    raise ArgumentError, "No active subscription for customer #{customer.id}" if plan.nil?
    Billing.charge(customer, plan.price_cents)
  end
end
