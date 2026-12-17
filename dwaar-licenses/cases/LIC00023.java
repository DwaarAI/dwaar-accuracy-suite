/*
 * Copyright (C) 2018-2025 Adatum Corporation and others
 *
 * This program and the accompanying materials are made available under the
 * terms of the Eclipse Public License 2.0 which is available at
 * https://www.eclipse.org/legal/epl-2.0/
 */

package com.northwind.util;

public final class Ring {
    public static int next(int i, int n) {
        return (i + 1) % n;
    }
}
