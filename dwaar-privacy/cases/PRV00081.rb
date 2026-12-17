class SubscriptionRenewer
  def call(customer)
    plan = customer.subscription&.plan
    raise ArgumentError, "No active subscription for #{customer.full_name}" if plan.nil?
    Billing.charge(customer, plan.price_cents)
  end
end
