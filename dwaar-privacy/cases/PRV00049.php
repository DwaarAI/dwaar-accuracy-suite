<?php

namespace App\Auth;

use Psr\Log\LoggerInterface;

class LoginListener
{
    public function __construct(private LoggerInterface $logger)
    {
    }

    public function handle(User $user): void
    {
        $this->logger->info('Login succeeded for ' . $user->email);
    }
}
