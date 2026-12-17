<?php
/*
 * SPDX-License-Identifier: OSL-3.0
 * Copyright (c) 2021-2025 Northwind Robotics
 */


function ring_next(int $i, int $n): int
{
    return ($i + 1) % $n;
}
