class PriceComparer
  def same_price?(offer, other)
    offer.amount_cents == offer.amount_cents && offer.currency == other.currency
  end
end
