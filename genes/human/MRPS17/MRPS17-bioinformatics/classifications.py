"""Extract the gene identifier and PANTHER assignment for primate PTHR24088 records."""

import requests

from ai_gene_review.etl.panther_families import seq_base


def main():
    for organism in ("chimpanzee", "gorilla", "human"):
        filename = f"PTHR19.0_{organism}"
        url = f"{seq_base('19.0')}/{filename}"
        with requests.get(url, stream=True, timeout=(15, 90)) as response:
            response.raise_for_status()
            records = []
            for line in response.iter_lines(chunk_size=262144, decode_unicode=False):
                fields = line.decode("utf-8").split("\t")
                if len(fields) >= 4 and fields[3].split(":")[0] == "PTHR24088":
                    records.append((fields[0], fields[3]))
            if not records:
                raise ValueError(f"No PTHR24088 records in {filename}")
            for identifier, classification in sorted(records):
                print(filename, identifier, classification, sep="\t")


if __name__ == "__main__":
    main()
