// SPDX-License-Identifier: LGPL-2.1-only
// Copyright (c) 2021-2025 Northwind Robotics

#include <vector>

int sum(const std::vector<int>& v) {
    int s = 0;
    for (int x : v) s += x;
    return s;
}
