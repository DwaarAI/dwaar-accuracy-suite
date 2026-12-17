<?php

namespace App\Billing;

class InvoiceService
{
    public function invoice(Customer $customer): void
    {
        if (!$customer->billingAddress) {
            throw new \RuntimeException('No billing address for ' . $customer->email);
        }
    }
}
