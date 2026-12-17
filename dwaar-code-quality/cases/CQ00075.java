package com.example.config.p514840;

import java.io.FileInputStream;
import java.io.IOException;
import java.util.Properties;

public class ConfigLoader {
    public Properties load(String path) throws IOException {
        Properties props = new Properties();
        FileInputStream in = new FileInputStream(path);
        props.load(in);
        return props;
    }
}
