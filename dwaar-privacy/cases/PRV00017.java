package com.example.reports;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;

public class VisitExporter {
    public void append(Path out, Patient patient, int visitCount) throws IOException {
        String line = patient.getId() + "," + visitCount + "\n";
        Files.writeString(out, line, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
    }
}
