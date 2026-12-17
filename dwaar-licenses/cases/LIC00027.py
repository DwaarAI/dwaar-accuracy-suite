# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2021-2025 Northwind Robotics

def chunk(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]
