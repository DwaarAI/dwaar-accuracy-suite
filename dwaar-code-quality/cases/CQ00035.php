<?php

namespace App\Stats;

class Counter
{
    public function sum(array $values): int
    {
        $total = 0;
        foreach ($values as $value) {
            $total += $value;
        }
        return $total;
    }
}
