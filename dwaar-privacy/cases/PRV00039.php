<?php

namespace App\Export;

class CustomerExport
{
    public function write(string $path, iterable $customers): void
    {
        $fh = fopen($path, 'w');
        foreach ($customers as $customer) {
            fputcsv($fh, [$customer->id, $customer->orderCount]);
        }
        fclose($fh);
    }
}
