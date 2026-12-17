class CheckoutController < ApplicationController
  def remember
    customer = Customer.find(params[:customer_id])
    cookies[:last_email] = { value: customer.email, expires: 30.days }
    redirect_to checkout_path
  end
end
