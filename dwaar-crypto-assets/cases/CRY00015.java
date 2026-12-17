package com.acme.crypto;

import javax.crypto.Cipher;

public final class LegacyBatchFile {
    public static Cipher cipher() throws Exception {
        return Cipher.getInstance("DESede/ECB/PKCS5Padding");
    }
}
