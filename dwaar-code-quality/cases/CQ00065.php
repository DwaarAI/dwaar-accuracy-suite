<?php

namespace App\Http;

class StatusLabel
{
    public function label(int $code): string
    {
        if ($code >= 500) {
            return 'server error';
        } elseif ($code >= 400) {
            return 'client error';
        }
        return 'ok';
    }
}
