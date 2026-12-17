<?php

namespace App\Inventory;

class StockChecker
{
    public function changed(Item $before, Item $after): bool
    {
        return $before->quantity !== $before->quantity;
    }
}
