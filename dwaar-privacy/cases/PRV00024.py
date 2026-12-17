import csv


def export_customers(customers, path):
    with open(path, "w", newline="") as fh:
        writer = csv.writer(fh)
        for customer in customers:
            writer.writerow([customer.email, customer.phone_number])
