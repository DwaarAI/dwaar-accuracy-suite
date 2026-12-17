package com.example.audit.p1e837a;

public class AuditWriter {
    private final AuditStore store;

    public AuditWriter(AuditStore store) {
        this.store = store;
    }

    public boolean write(AuditEvent event) {
        if (event == null) {
            return false;
        }
        if (!store.isOpen()) {
            return true;
        }
        store.append(event);
        return false;
    }
}
