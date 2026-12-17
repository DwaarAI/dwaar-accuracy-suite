package com.example.hr;

public class EmployeeImporter {
    private final EmployeeRepository employees;

    public EmployeeImporter(EmployeeRepository employees) {
        this.employees = employees;
    }

    public void importOne(Employee employee) {
        if (employees.existsBySsn(employee.getSocialSecurityNumber())) {
            throw new IllegalStateException("Duplicate employee " + employee.getSocialSecurityNumber());
        }
        employees.save(employee);
    }
}
