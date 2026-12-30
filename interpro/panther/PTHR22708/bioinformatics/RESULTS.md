# LRRC56 annotation sources

PANTHER 19.0 assigns the human, mouse, frog and green algal proteins to SF0. The 921-residue algal entry carries release identifier CHLRE_01g043650v5. The published ODA8 locus is Cre01.g043650.t1. Two additional leaves form SF2. The release tree has 39 SF0 and two SF2 leaves. The broader InterPro entry counts 1,599 proteins across proteomes. The PAINT snapshot contains 78 node identifiers and zero annotated node gains for PTHR22708.

From the repository root with the PANTHER 19.0 SQLite database in the normal cache, regenerate the cross-reference table and the release counts with these commands.

```sh
dir=interpro/panther/PTHR22708/bioinformatics
python "$dir/representatives.py" > "$dir/representatives.tsv"
python -c 'from collections import Counter; from pathlib import Path; from ai_gene_review.etl.panther_release import PantherRelease; t=PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite")).tree("PTHR22708"); print(Counter(t.subfamily_of[k] for k,n in t.nodes.items() if n.long_id))'
```

The interaction table matches each imported human protein-binding row by target, partner and PMID. It preserves tested isoforms, fragment ranges and assay details. The table contains 21 distinct IntAct records for seven screen partners, with three assay records per partner. For IFT88, the search returned no matching IntAct record for PMID:30388400. The human coimmunoprecipitation is documented in that paper.

```sh
python "$dir/interactions.py" > "$dir/interactions.tsv"
curl -fsSL https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go | awk '/^UniProtKB-SubCell:SL-0066 /' > "$dir/location-mapping.txt"
```

The Swiss-Prot location mapping asserts cilium. The separate motile-cilium proposal rests on the mouse airway tissue result and independent frog imaging.
