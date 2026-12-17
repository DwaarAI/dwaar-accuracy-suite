/*
 * SPDX-License-Identifier: EPL-2.0
 * Copyright (c) 2021-2025 Northwind Robotics
 */

package com.northwind.util;

public final class Ring {
    public static int next(int i, int n) {
        return (i + 1) % n;
    }
}
