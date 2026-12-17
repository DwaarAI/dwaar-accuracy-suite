<?php

namespace App\Crm;

use GuzzleHttp\Client;

class ContactSync
{
    public function sync(User $user): array
    {
        $client = new Client(['base_uri' => 'https://crm.example.com']);
        $response = $client->post('/api/contacts/search', ['json' => ['email' => $user->email]]);
        return json_decode((string) $response->getBody(), true);
    }
}
