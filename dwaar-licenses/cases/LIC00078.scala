/*
 * SPDX-License-Identifier: CDDL-1.0
 * Copyright (c) 2021-2025 Northwind Robotics
 */

package com.northwind.util

object Ring {
  def next(i: Int, n: Int): Int = (i + 1) % n
}
