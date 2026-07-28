import csv

with open("stock.csv", "r") as file:

    reader = csv.DictReader(file)

    print("---- RESTOCK REPORT ---- ")

    for row in reader:

        item = row["Item"]
        quantity = int(row["Quantity"])
        threshold = int(row["Threshold"])

        if quantity < threshold:
            print(f"{item} Needs Reorder")
        else:
            print(f"{item} Stock OK")

with open("stock.csv", "r") as infile, open("restock_report.csv", "w", newline="") as outfile:

    reader = csv.DictReader(infile)

    fieldnames = ["Item", "Quantity", "Threshold", "Status"]

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)

    writer.writeheader()

    for row in reader:

        quantity = int(row["Quantity"])
        threshold = int(row["Threshold"])

        if quantity < threshold:
            status = "Needs Reorder"
        else:
            status = "Stock OK"

        writer.writerow({
            "Item": row["Item"],
            "Quantity": quantity,
            "Threshold": threshold,
            "Status": status
        })

print("restock_report.csv created successfully!")