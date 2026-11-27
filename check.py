import csv


def write_contacts_to_file(filename, contacts):
    with open(filename,'w',newline='') as fh:
        field_names = list(contacts[0].keys())
        writer = csv.DictWriter(fh, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(contacts)

def read_contacts_from_file(filename):
    with open(filename,'r', newline='') as fh:
        reader = csv.DictReader(fh)
        contacts = []
        for row in reader:
            row["favorite"] = row["favorite"] == "True"
            contacts.append(row)
    return contacts
    