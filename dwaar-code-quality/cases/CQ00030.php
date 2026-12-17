<?php

namespace App\Catalog;

class FirstAvailable
{
    public function find(array $products): ?Product
    {
        foreach ($products as $product) {
            if ($product->inStock) {
                return $product;
            }
            continue;
        }
        return null;
    }
}
