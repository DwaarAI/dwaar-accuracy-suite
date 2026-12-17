/*
 * SPDX-License-Identifier: GPL-2.0-only WITH Linux-syscall-note
 * Copyright (c) 2021-2025 Northwind Robotics
 */

#ifndef RING_H
#define RING_H

#include <stddef.h>

size_t ring_next(size_t i, size_t n);

#endif
