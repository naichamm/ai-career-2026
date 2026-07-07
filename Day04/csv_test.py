import csv
with open("Day04/data.csv", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"]
        credit = int(row["credit"])
        loan = int(row["loan"])

        print(name)
        print(credit + 50)
        print(loan)