package com.example.io.p0d44b3;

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
            storage.flush();
        }
        return ok;
    }
}
