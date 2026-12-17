#!/bin/sh
psql "postgres://app:$DB_PASSWORD@db:5432/app" -c 'select 1'
