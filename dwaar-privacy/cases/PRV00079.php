<?php

namespace App\Auth;

use Psr\Log\LoggerInterface;

class LogoutListener
{
    public function __construct(private LoggerInterface $logger)
    {
    }

    public function handle(User $user): void
    {
        $this->logger->notice(sprintf('Logout for %s', $user->email));
    }
}
