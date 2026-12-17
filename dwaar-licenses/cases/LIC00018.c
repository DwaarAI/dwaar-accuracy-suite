/*
 * SPDX-License-Identifier: MIT
 * Copyright (c) 2024 Northwind Robotics
 *
 * Clean-room implementation. No code from GNU coreutils (GPL) was read or copied.
 */

#include <stddef.h>

size_t ring_next(size_t i, size_t n)
{
	return (i + 1) % n;
}
