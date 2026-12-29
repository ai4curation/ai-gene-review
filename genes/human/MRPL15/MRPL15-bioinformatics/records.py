"""Extract MRPL15 immunofluorescence results, LIFEdb assay scope, and plant sequence records."""

from xml.etree import ElementTree
import requests
import yaml
from Bio.Align import PairwiseAligner


def fetch(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def main():
    root = ElementTree.fromstring(
        fetch("https://www.proteinatlas.org/ENSG00000137547.xml").content
    )
    expression = root.find(".//entry/cellExpression")
    print(
        "HPA MRPL15",
        expression.findtext("verification"),
        expression.findtext("summary"),
        sep="\t",
    )
    for antibody in root.findall(".//antibody"):
        for assay in antibody.findall("cellExpression/subAssay"):
            image = assay.find("image")
            if image is not None and image.get("description"):
                print(
                    antibody.get("id"),
                    assay.get("subtype"),
                    image.get("description"),
                    sep="\t",
                )
            for data in assay.findall("data"):
                locations = [x.text for x in data.findall("location")]
                print(
                    antibody.get("id"),
                    data.findtext("cellLine"),
                    ", ".join(locations) or "(no location reported)",
                    sep="\t",
                )
    methods = yaml.safe_load(
        fetch(
            "https://raw.githubusercontent.com/geneontology/go-site/master/metadata/gorefs.yaml"
        ).text
    )
    life = next(item for item in methods if item["id"] == "GO_REF:0000054")
    print(life["id"], life["title"], sep="\t")
    print(life["id"], " ".join(life["description"].split()), sep="\t")
    aligner = PairwiseAligner(
        mode="global",
        match_score=2,
        mismatch_score=-1,
        open_gap_score=-5,
        extend_gap_score=-1,
    )
    for acc in ("Q9FLF3", "A0A067D6N7", "A0A067EDX3", "M4E6B6", "A0A078F2W6", "P25873"):
        record = fetch(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
        seq = record["sequence"]["value"]
        refs = record["uniProtKBCrossReferences"]
        scaffolds = sorted(ref["id"] for ref in refs if ref["database"] == "EMBL")
        domains = sorted(ref["id"] for ref in refs if ref["database"] == "InterPro")
        if acc == "Q9FLF3":
            anchor = seq
        aln = aligner.align(anchor, seq)[0]
        start, end = aln.aligned[0][0][0] + 1, aln.aligned[0][-1][-1]
        print(
            acc,
            record["organism"]["scientificName"],
            len(seq),
            "EMBL",
            ",".join(scaffolds) or "-",
            "InterPro",
            ",".join(domains),
            "Q9FLF3 interval",
            f"{start}-{end}",
            "identical",
            aln.counts().identities,
            sep="\t",
        )


if __name__ == "__main__":
    main()
