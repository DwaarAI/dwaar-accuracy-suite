<?php

namespace App\Orders;

class Basket
{
    public function isEmpty(array $items): bool
    {
        return count($items) === 0;
    }
}
