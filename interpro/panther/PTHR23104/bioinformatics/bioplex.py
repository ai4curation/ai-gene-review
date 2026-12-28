"""Select the MCFD2–LMAN1 association from the published 293T BioPlex 3.0 table."""
import csv
import sys
import requests

url = "https://bioplex.hms.harvard.edu/data/BioPlex_293T_Network_10K_Dec_2019.tsv"
with requests.get(url, stream=True, timeout=30) as response:
    response.raise_for_status()
    response.encoding = "utf-8"
    reader = csv.DictReader(response.iter_lines(decode_unicode=True), delimiter="\t")
    writer = csv.DictWriter(sys.stdout, fieldnames=reader.fieldnames, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for row in reader:
        if {row["UniprotA"], row["UniprotB"]} == {"Q8NI22", "P49257"}:
            writer.writerow(row)
