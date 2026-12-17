class OrderCanceller
  def call(order)
    order.update!(status: "cancelled")
    OrderMailer.cancelled(order).deliver_later
    order
  end
end
