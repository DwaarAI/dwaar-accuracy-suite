<?php

namespace App\Http;

class RememberController
{
    public function store(User $user): void
    {
        setcookie('remember_email', $user->email, time() + 2592000, '/', '', true, true);
    }
}
