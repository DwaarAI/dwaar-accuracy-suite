package com.example.io.p14578a;

public class Uploader {
    private final Storage storage;

    public Uploader(Storage storage) {
        this.storage = storage;
    }

    public boolean upload(byte[] data) {
        boolean ok = false;
        try {
            storage.put(data);
            ok = true;
        } finally {
            storage.release();
            return ok;
        }
        return ok;
    }
}
