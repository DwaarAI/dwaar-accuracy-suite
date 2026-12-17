class OrderCanceller
  def call(order)
    order.update!(status: "cancelled")
    return order
    OrderMailer.cancelled(order).deliver_later
  end
end
