# HAPLN1 (hyaluronan and proteoglycan link protein 1) — curation notes

Human P10915. Also "cartilage link protein", CRTL1. Reviewed 2026-12-16.

No provider deep-research file is available for this gene (no research-provider
credentials in this environment), so this file is the hand-written substitute.
Everything below carries its provenance inline.

## What the protein is

A 354-residue secreted glycoprotein built from one immunoglobulin (V-set) domain
followed by two link (proteoglycan tandem repeat) modules
[source: file:human/HAPLN1/HAPLN1-uniprot.txt "DOMAIN 38..152"]. The complete human
sequence was deduced from cDNA in 1990
[source: PMID:2286376 "The deduced amino acid sequence is 354 residues long."], and the
four-member HAPLN family was defined in 2003
[source: PMID:12663660 "We describe a vertebrate hyaluronan and proteoglycan binding link protein gene family (HAPLN), consisting of four members including cartilage link protein."].

Its documented activity is to lock a hyalectan onto hyaluronan: the Ig domain binds
the hyalectan G1 domain while the link modules bind the hyaluronan chain, producing a
ternary complex that is far more stable than either pairwise interaction
[source: file:human/HAPLN1/HAPLN1-uniprot.txt "Stabilizes the aggregates of proteoglycan monomers with hyaluronic acid in the extracellular cartilage matrix."],
[source: Reactome:R-HSA-2318623 "stabilized by HAPLN1 which forms a ternary complex with the G1 domain of ACAN and HA"].

It is widely expressed and only weakly expressed in brain
[source: file:human/HAPLN1/HAPLN1-uniprot.txt "TISSUE SPECIFICITY: Widely expressed. Weakly expressed in the brain."],
which separates it from the two brain-restricted paralogues HAPLN2 and HAPLN4
[source: PMID:12663660 "Two of the four link protein genes (HAPLN2 and HAPLN4) were restricted in expression to the brain/central nervous system, while one of the four genes (HAPLN3) was widely expressed."].

## Is HAPLN1 a proteoglycan? No.

This is the question behind the `GO:0140150` gel-phase-of-interstitial-matrix
annotations, so it is worth settling explicitly.

1. **UniProt records no glycosaminoglycan attachment site.** The only carbohydrate
   features on P10915 are two predicted N-glycosylation sites
   [source: file:human/HAPLN1/HAPLN1-uniprot.txt "/note= ... N-linked (GlcNAc...) asparagine"],
   at Asn-21 and Asn-56. There is no `O-linked (Xyl...)` feature, which is how
   UniProt records a glycosaminoglycan attachment serine.
2. **The absence is informative, not merely unannotated.** UniProt does record these
   sites when they are known: aggrecan carries seven experimentally evidenced
   chondroitin-sulfate attachment serines
   [source: file:human/ACAN/ACAN-uniprot.txt "/note= ... O-linked (Xyl...) (chondroitin sulfate) serine"]
   and decorin carries the glycosaminoglycan serine of a canonical class-I SLRP
   [source: file:human/DCN/DCN-uniprot.txt "/note= ... O-linked (Xyl...) (glycosaminoglycan) serine"].
3. **Reactome states the point directly.** In describing the cartilage aggregate it
   calls aggrecan the glycosaminoglycan-bearing partner
   [source: Reactome:R-HSA-2318623 "The core protein is highly glycosylated, mostly by the glycosaminoglycan (GAG) chains chondroitin sulphate (CS) and keratan sulphate (KS)."]
   and HAPLN1 a glycoprotein
   [source: Reactome:R-HSA-2318623 "ACAN, HA and the small glycoprotein HAPLN1, known as Link protein, are found in huge multi-molecular aggregates"].
4. **The family name is a trap.** The PANTHER family P10915 belongs to is named after
   its proteoglycan members
   [source: file:human/HAPLN1/HAPLN1-uniprot.txt "PANTHER; PTHR22804; AGGRECAN/VERSICAN PROTEOGLYCAN; 1."],
   and the HAPLN genes sit next to the hyalectan genes in the genome
   [source: PMID:12663660 "all four HAPLN genes were located immediately adjacent to the four CSPG core protein genes creating four pairs of CSPG-HAPLN genes within the mammalian genome"].
   Family membership and genomic neighbourhood are not glycanation.

So HAPLN1 is a non-collagenous **glycoprotein** constituent of the matrix that acts
on proteoglycans, not a proteoglycan. `GO:0140150` is defined as the hydrogel
"Composed of proteoglycans such as hyaluronan and lectin-binding proteoglycans,
SPOCK proteoglycans and small leucin-rich proteoglycan (SLRP)" (OLS, 2026-12-16),
so the matching compartment term for HAPLN1 is `GO:0140149` non-collagenous component
of interstitial matrix.

### The honest counter-argument

HAPLN1 is physically inside the hydrogel it stabilises — it is a constituent of the
aggrecan–hyaluronan aggregate whose charge density holds the water. Read as a pure
location, "gel phase" is not false for HAPLN1. The reason to move it anyway is that
the GO:0140150 / GO:0140149 pair, as GO uses it, partitions the interstitial matrix by
*what the molecule is* (proteoglycan versus glycoprotein), following the matrisome and
proteoglycan-nomenclature classifications, not by which millilitre of matrix the
molecule occupies. Under that reading HAPLN1 belongs with the glycoproteins. The
tension is in the term definitions rather than in this gene, and is recorded as a
suggested question.

## Where it is

Recovered by ECM-enriched proteomics from human aorta (PMID:20551380), varicose vein
wall (PMID:27068509), stem-cell-derived matrices (PMID:28327460) and endothelial-cell
matrix (PMID:23979707) — interstitial, non-basement-membrane compartments. UniProt
records "Secreted, extracellular space, extracellular matrix". The brain annotations
(synapse, perineuronal net) are real but peripheral for this paralogue, which is only
weakly expressed in brain.

## ARBA rule behind the IEA row

The electronic `GO:0140150` row cites `ARBA:ARBA00096892`. The rule was fetched from
https://rest.uniprot.org/arba/ARBA00096892 on 2026-12-16: 18 condition sets, single
annotation `GO:0140150`. Human P10915 satisfies set 2 (`IPR007110` Ig-like domain AND
`IPR016186` C-type lectin-like/link domain superfamily AND taxon Primates); mouse
Q9QUP5 satisfies set 1 (`IPR000538` Link domain AND `IPR003599` Ig subtype AND taxon
Mus). No condition set tests for a glycosaminoglycan attachment site, so the rule
cannot distinguish a hyalectan from a link protein. Correcting the curated rows
without restricting this rule leaves the IEA row re-asserting the same claim. See
`issues/go-annotation/6734/shadow.md`.
