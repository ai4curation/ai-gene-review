"""Join ape release accessions to Ensembl loci; report human homologous interval overlaps."""
import requests

ACCESSIONS = ["A0A2I3TB33", "A0A2I2ZMH5", "K7DHP6", "A0A2I2Y3N5", "A0A2I3TI44", "A0A2I3RPA9"]
ALIGNED_LOCI = {"A0A2I3TI44", "A0A2I3RPA9"}


def get(url, params=None):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=45)
    response.raise_for_status()
    return response.json()


def human_overlaps(accession, gene):
    region = f"{gene['seq_region_name']}:{gene['start']}-{gene['end']}"
    params = [("species_set", "pan_troglodytes"), ("species_set", "homo_sapiens"), ("method", "LASTZ_NET")]
    blocks = get("https://rest.ensembl.org/alignment/region/pan_troglodytes/" + region, params)
    for block in blocks:
        for segment in block["alignments"]:
            if segment["species"] != "homo_sapiens":
                continue
            target = f"{segment['seq_region']}:{segment['start']}-{segment['end']}"
            genes = get("https://rest.ensembl.org/overlap/region/homo_sapiens/" + target, {"feature": "gene"})
            for hit in sorted(genes, key=lambda x: x["id"]):
                print("Ensembl LASTZ_NET", accession, region, target, hit["id"],
                      hit.get("external_name") or "(unnamed)", hit["biotype"], sep="\t")


def main():
    for accession in ACCESSIONS:
        record = get("https://rest.uniprot.org/uniprotkb/" + accession + ".json")
        refs = record["uniProtKBCrossReferences"]
        for row in refs:
            if row["database"] == "PANTHER":
                print("UniProt", accession, "PANTHER", row["id"], sep="\t")
        ids = sorted({p["value"].split(".")[0] for r in refs if r["database"] == "Ensembl"
                      for p in r.get("properties", []) if p["key"] == "GeneId"})
        for gid in ids:
            gene = get("https://rest.ensembl.org/lookup/id/" + gid)
            print("Ensembl", accession, gid, gene["assembly_name"], gene["seq_region_name"],
                  gene["start"], gene["end"], gene["biotype"], gene.get("display_name") or "(unnamed)", sep="\t")
            if accession in ALIGNED_LOCI:
                human_overlaps(accession, gene)


if __name__ == "__main__":
    main()
