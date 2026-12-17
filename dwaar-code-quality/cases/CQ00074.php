<?php

namespace App\Shipping;

class Carrier
{
    public function days(string $service): int
    {
        $days = 5;
        switch ($service) {
            case 'express':
                $days = 1;
                break;
            case 'priority':
                $days = 2;
                break;
        }
        return $days;
    }
}
