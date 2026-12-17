/*
 * Copyright (C) 2004, 2011 Adatum Corporation
 *
 * All rights reserved. This program and the accompanying materials are made
 * available under the terms of the Eclipse Public License v1.0 which
 * accompanies this distribution, and is available at
 * http://www.eclipse.org/legal/epl-v10.html
 */

package com.northwind.util;

public final class Ring {
    public static int next(int i, int n) {
        return (i + 1) % n;
    }
}
