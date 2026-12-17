/*
 * SPDX-License-Identifier: GPL-2.0-only
 * Copyright (c) 2021-2025 Northwind Robotics
 */

#include <stddef.h>

size_t ring_next(size_t i, size_t n)
{
	return (i + 1) % n;
}
