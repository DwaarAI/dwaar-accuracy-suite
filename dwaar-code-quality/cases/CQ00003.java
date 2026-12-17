package com.example.audit.pa92eda;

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
            return false;
        }
        store.append(event);
        return false;
    }
}
