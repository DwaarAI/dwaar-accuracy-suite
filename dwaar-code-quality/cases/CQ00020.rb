class LateFee
  def amount(days_late)
    if days_late > 30
      2500
    elsif days_late > 30
      1000
    else
      0
    end
  end
end
