<?php

namespace App\Model;

class Invoice
{
    private string $number;

    public function setNumber(string $number): void
    {
        $this->number = $number;
    }
}
