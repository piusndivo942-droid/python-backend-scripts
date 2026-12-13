import csv

seen_rows = set()
cleaned_rows = []

with open(
    "messy_contacts.csv", mode="r", newline="", encoding="utf-8-sig"
) as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        name = (row.get("Full Name") or "").strip().title()
        email = (row.get("Email") or "").strip().lower()
        city = (row.get("City") or "").strip().title()

        raw_phone = row.get("Phone") or ""
        digits = "".join(ch for ch in raw_phone if ch.isdigit())
        phone = "254" + digits[-9:] if len(digits) >= 9 else digits

        clean_record = (name, email, phone, city)
        if any(clean_record) and clean_record not in seen_rows:
            seen_rows.add(clean_record)
            cleaned_rows.append(clean_record)

with open("cleaned_contacts.csv", mode="w", newline="", encoding="utf-8") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(["Full Name", "Email", "Phone", "City"])
    writer.writerows(cleaned_rows)

print(f"Done! Saved {len(cleaned_rows)} unique rows to cleaned_contacts.csv")
