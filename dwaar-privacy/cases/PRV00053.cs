namespace Example.Payments;

public class CardCharger
{
    public void Charge(Customer customer, decimal amount)
    {
        if (!customer.HasCardOnFile)
        {
            throw new InvalidOperationException($"No card on file for {customer.FullName}");
        }
    }
}
