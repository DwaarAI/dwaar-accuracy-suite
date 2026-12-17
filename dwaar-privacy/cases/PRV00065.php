<?php

namespace App\Http;

class RememberController
{
    public function store(User $user): void
    {
        setcookie('remember_ref', (string) $user->id, time() + 2592000, '/', '', true, true);
    }
}
