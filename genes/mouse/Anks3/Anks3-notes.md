# Anks3 (mouse, UniProtKB:Q9CZK6) — curation notes

Review opened from the LitScan gene-gap handoff for PMID:43156877 (issue 8424).

Deep research: `just deep-research mouse Anks3 --provider perplexity` failed in this
environment (the recipe reported that the perplexity provider is not available and that
only claude_code is), so no `Anks3-deep-research-*.md` file was generated. These notes
stand in for it; every claim below is anchored to a cached publication or to the cached
UniProt record. The human paralogue folder `genes/human/ANKS3/` holds an Affinage report
that was read for family background but is not cited here (its claims are human-specific
and duplicated by the primary papers below).

## What the protein is

655 aa; six N-terminal ANK repeats (34–220), a C-terminal SAM domain (424–487), a
disordered linker (314–426) and a predicted coiled coil (500–575)
(`file:mouse/Anks3/Anks3-uniprot.txt`). PANTHER PTHR24184:SF6; InterPro IPR047238
(ANKS3_SAM), IPR002110 (Ankyrin_rpt), IPR001660 (SAM).

## Interaction partners, and what each one means

Mouse Anks3 sits in a SAM-domain network with Anks6 and Bicc1, and separately binds the
NIMA-family kinases.

- **Anks6** — SAM–SAM, confirmed by yeast two-hybrid and co-IP, with rat Anks6 residue 823
  critical [source: PMID:26327442 "binding between the two proteins occurs through their sterile alpha motif (SAM) and that the amino acid 823 in rat ANSK6 is key for this interaction"].
  Also recovered in PMID:25671767 and PMID:26188091.
- **Bicc1** — co-purified with Anks3
  [source: PMID:25671767 "Anks3 interacts with several NPHPs as well as with Bicc1 and the oxygen-sensitive asparaginyl hydroxylase HIF1AN"].
  ANKS3 bridges ANKS6 onto Bicc1:
  [source: PMID:29290488 "However, ANKS3 recruited ANKS6 to Bicc1, and the three proteins together cooperatively generated giant macromolecular complexes."]
  This bridging, not bare binding, is the informative molecular function.
- **Nek7** — binds through the ANK repeats and is held out of the nucleus
  [source: PMID:26188091 "Importantly, Anks3 retained Nek7 in the cytoplasm"]. Note the
  same paper reports that the modification of Anks3 was specific for Nek7 and
  [source: PMID:26188091 "did not occur in the presence of Nek8"], which is a statement
  about the modification, not about the Nek8 interaction; UniProt still records a NEK8
  interaction from this paper and from PMID:25671767.
  The informative function here is the retention, not the binding: UniProt curates the
  consequence from the same paper
  [source: file:mouse/Anks3/Anks3-uniprot.txt "this interaction alters the subcellular distribution of NEK7 by preventing its nuclear translocation"],
  which is what `GO:0140311` protein sequestering activity covers (binding to a protein to
  prevent it from interacting with other partners, or to inhibit its localization to the
  area of the cell or complex where it is active). So the Nek7
  row carries both `GO:0019901` (the partner is a kinase) and `GO:0140311` (what the
  binding does), and `GO:0140311` is the molecular function of the second core function.
  The two Nek8 rows stay at `GO:0019901` alone; no comparable retention of Nek8 has been
  shown.
- **Nphp1** — Anks3 reaches the NPHP1-4-8 module through Nphp1, which also limits Anks3
  self-assembly
  [source: PMID:25671767 "In multi-ciliated epidermal cells, GFP-tagged Anks3 localizes to the cilium, but forms large aggregates in the absence of NPHP1, indicating that the negatively charged NPHP1 curtails the polymerization of Anks3."]
  The informative claim here is about NPHP1 acting on Anks3, not about an Anks3 activity,
  so the GOA row adds nothing beyond bare binding.
- **Hif1an** — Anks3 is the *substrate*: it is
  [source: file:mouse/Anks3/Anks3-uniprot.txt "Hydroxylated at Asn-96, most probably by HIF1AN"].
  Being an enzyme's substrate is not a molecular function of Anks3.

## Mechanism: an antagonist of Bicc1 mRNA binding

The strongest mouse-specific mechanism comes from PMID:37733651, which is a mouse
genetics plus reconstitution study despite the ANKS3/human-style naming in its title:

- A targeted mouse allele randomises laterality:
  [source: PMID:37733651 "However, intercrossing revealed that all homozygous mutants (Anks3Δ/Δ) died before or immediately after birth, showing situs inversions (2/9) or heterotaxia (7/9) characterized by abnormal lung and liver lobation, cardiac malformations, and malpositioning of abdominal and thoracic vessels (Fig 1A and S1 Table)."]
  Nodal was bilaterally symmetric at the node in `Anks3Δ/Δ` embryos.
- The readout is Bicc1-mediated *Dand5* decay:
  [source: PMID:37733651 "Here, we show that a targeted deletion in the murine Anks3 gene leads to left-right patterning defects and ectopic down-regulation of the Bicc1-regulated Dand5 3′ UTR reporter."]
- The molecular switch:
  [source: PMID:37733651 "AlphaFold structure predictions of protein complexes and their biochemical validation by in vitro reconstitution reveal a novel interaction of the C-terminal coiled coil domain of ANKS3 with Bicc1 that inhibits binding of target mRNAs, depending on the conformation of ANKS3 and its regulation by ANKS6."]
- And endogenous Anks3 does this in mouse cells:
  [source: PMID:37733651 "We found that Anks3 knockdown increased the co-immunoprecipitation of both Bicc1 and Adcy6 transcripts on average 5-fold, whereas the binding to β-actin control mRNA was largely unchanged (Fig 5B)."]
- ANKS6 reverses the inhibition:
  [source: PMID:37733651 "By sequestering the ANKS3 SAM domain, ANKS6 liberates the Bicc1 SAM domain to self-polymerize in Bicc1-ANKS3-ANKS6 heterooligomers."]

So Anks3 is not merely required for left-right patterning: it is a component of the
regulatory ribonucleoprotein and its coiled coil performs the inhibition. That passes the
participation test in CLAUDE.md (which entity does the work), so `GO:0007368` and
`GO:1902373` are proposed as NEW rows rather than left as phenotype.

## Localisation

Renal cilia in vivo [source: PMID:26327442 "ANKS3 is present in renal cilia"], and
cytoplasmic in cell assays
[source: PMID:26188091 "Importantly, Anks3 retained Nek7 in the cytoplasm"]. The
cilium evidence does not resolve axoneme vs basal body vs ciliary membrane, so `GO:0005929`
stays as the location. Cytoplasm is never a core location in a eukaryote
(`projects/CYTOPLASM.md`), and none of the three cytoplasm rows resolves to cytosol, so all
three are `KEEP_AS_NON_CORE`.

## Kidney knockdown

[source: PMID:26327442 "Downregulated expression of Anks3 in vivo in mice by Locked Nucleic Acid (LNA) modified antisense oligonucleotides was associated with increased transcription of vasopressin-induced genes, suggesting changes in renal water permeability, and altered transcription of genes encoding proteins involved in cilium structure, apoptosis and cell proliferation."]
These are transcriptional read-outs of a knockdown, several steps from any
Anks3 activity; UniProt itself hedges
[source: file:mouse/Anks3/Anks3-uniprot.txt "May be involved in vasopressin signaling in the kidney."]
No vasopressin-signalling or apoptosis term is proposed.

## The handoff paper (PMID:43156877)

Answering the handoff's question — does the paper report an experimental function for
Anks3 itself? **No molecular function.** It reports a null phenotype: CRISPR deletion of
mouse *Anks3* exons 3–5, no homozygotes among 199 live-born pups, and
[source: PMID:43156877 "Collectively, these findings demonstrate that complete loss of Anks3 is incompatible with postnatal survival and results in significant embryonic lethality between E4.5 and E10.5."]
Its own framing is that the function is still open:
[source: PMID:43156877 "Although ANKS3 has been classified as a member of the ANKS family, its precise role remains elusive."]
and
[source: PMID:43156877 "Given the limited number of studies on ANKS3, its essential roles in early embryogenesis may extend beyond its currently recognized ciliary functions."]

Knockout lethality establishes that the gene product is *necessary*, which is not the same
as participation (CLAUDE.md), and no embryo-development term is proposed from it. What the
paper does do for this review is make the 2010 MGI `ND` on `GO:0008150` stale, alongside
PMID:37733651 and PMID:26327442.

### An allele-strength discrepancy worth flagging

The paper states that
[source: PMID:43156877 "no knockout studies of ANKS3 have been reported in mammalian systems"],
but PMID:37733651 published a mouse `Anks3Δex10-11` allele in
2023 and PMID:26327442 an in vivo knockdown in 2015. More substantively, the two mouse
alleles die at very different stages:

| allele | lesion | stage of loss |
| --- | --- | --- |
| `Anks3Δex10-11` (PMID:37733651) | removes exons 10–11; homozygotes recovered at E8–P0 | [source: PMID:37733651 "died before or immediately after birth"] |
| `Anks3` exon 3–5 deletion (PMID:43156877) | removes the ANK-repeat exons | ~E4.5–E10.5, before the node forms |

E4.5–E10.5 is early enough that it cannot be explained by the laterality defect, which
arises at the 1–2 somite stage. Either the exon 3–5 allele is a stronger (or neomorphic)
lesion, or the two lines differ in background; this is recorded as a suggested question and
a knowledge gap rather than annotated. Neither paper cites the other's allele.
