# gpgP (C0QRP9, glucosyl-3-phosphoglycerate phosphatase GpgP, Persephonella marina EX-H1) notes

## Session 2026-12-19: new review, RHEA:31343 backing

### Backer choice

C0QRP9 (GPMPP_PERMH, Swiss-Prot, PE1) is the entry named in the staged SSSOM
comment for RHEA:31343 and is a sound backer: it carries RHEA:31343 (EC
3.1.3.85) in CC CATALYTIC ACTIVITY with experimental evidence (ECO:0000269
PubMed:17189358), and also RHEA:19309 (EC 3.1.3.70, the mannosyl reaction,
GO:0050531) with the same evidence. No PhysiologicalDirection line.

### Deep research

`just deep-research PERMH gpgP --provider perplexity` failed (provider not
available: "Available: asta, openscientist, claude_code"). `--provider asta`
ran but returned 19 papers unrelated to this gene (genome databases, proteomics,
influenza in seals), so the output was discarded and no deep-research file is
kept. The PMC full text of PMID:17189358 could not be fetched (PMC 403; the
PubMed MCP full-text call returned no text), so the cached publication is
abstract-only. The review is built from the UniProt record (fetched
2026-12-19) and the abstract.

### Biology

- Pathway: [source: PMID:17189358 "The pathway for the synthesis of glucosylglycerate (GG) in the thermophilic bacterium Persephonella marina is proposed based on the activities of recombinant glucosyl-3-phosphoglycerate (GPG) synthase (GpgS) and glucosyl-3-phosphoglycerate phosphatase (GpgP)."]
- Substrates: [source: PMID:17189358 "The recombinant GpgP protein, like the M. burtonii homologue, dephosphorylated GPG and mannosyl-3-phosphoglycerate (MPG) to GG and mannosylglycerate, respectively, yet at high temperatures the hydrolysis of GPG was more efficient than that of MPG."]
- Quaternary structure: [source: PMID:17189358 "Gel filtration indicates that GpgS is a dimeric protein, while GpgP is monomeric."]
- UniProt kinetics (ECO:0000269): KM 0.36-0.53 mM for GPG and 0.19-0.43 mM for
  MPG; Vmax 97-294 umol/min/mg with GPG versus 15.75-19.6 with MPG (70-90 C). So
  affinity is similar, turnover about 15-fold higher with GPG at 85-90 C.
- Cofactors: Mg(2+) and Co(2+), less Mn(2+) (ECO:0000269). The Mg(2+) binding
  residues (Asp6 nucleophile, Asp8, Asp210) are by similarity to O58690
  (Pyrococcus horikoshii MpgP).
- Family: HAD-like hydrolase superfamily, subfamily IIB, MPGP family
  (TIGR01486, IPR006381).

### Is there an MPG source in P. marina?

UniProt query (2026-12-19) of organism 123214 for EC 2.4.1.217
(mannosyl-3-phosphoglycerate synthase), 2.4.1.269, 2.4.1.266 and 3.1.3.70:
only GpgP (C0QRP9) and GpgS (C0QRQ2, EC 2.4.1.266) returned. A protein-name
query for mannosyl*/glucosyl*/mannosylglycerate returned GpgP, GpgS, two
protein O-mannosyltransferases and a glucosyl transferase I (PERMA_0404,
unreviewed). No MPG synthase is annotated, so the MPG phosphatase activity is
treated as a real retained family activity without a known physiological
substrate here (KEEP_AS_NON_CORE on GO:0050531), and the InterPro-derived
mannosylglycerate biosynthesis row as over-annotated. This is a computational
absence, not proof; see suggested question.

### Related reviews checked

No other review in genes/ uses GO:0050531, mentions glucosylglycerate or
mannosyl-3-phosphoglycerate (grep 2026-12-19). No shared terms to align.

### GOA rows (10) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0000287 magnesium ion binding | IDA PMID:17189358 | KEEP_AS_NON_CORE (cofactor) |
| GO:0000287 magnesium ion binding | IEA TreeGrafter | KEEP_AS_NON_CORE |
| GO:0005737 cytoplasm | IEA InterPro IPR006381 | ACCEPT (prokaryote: cytoplasm is informative, kept beside cytosol; see revision below) |
| GO:0005829 cytosol | IEA TreeGrafter | ACCEPT |
| GO:0016791 phosphatase activity | IDA PMID:17189358 | MODIFY -> NTR glucosyl-3-phosphoglycerate phosphatase activity + GO:0050531 |
| GO:0016791 phosphatase activity | IEA ARBA00026393 + PTN | TOO_GENERAL (entailed by kept GO:0050531) |
| GO:0050531 mannosyl-3-phosphoglycerate phosphatase activity | EXP PMID:17189358 | KEEP_AS_NON_CORE |
| GO:0050531 | IEA (IPR006381, RHEA:19309, EC 3.1.3.70) | KEEP_AS_NON_CORE |
| GO:0050897 cobalt ion binding | IDA | KEEP_AS_NON_CORE |
| GO:0051479 mannosylglycerate biosynthetic process | IEA InterPro IPR006381 | MARK_AS_OVER_ANNOTATED |

NEW: GO:0016138 glycoside biosynthetic process (IC). GO has no
glucosylglycerate process term; ChEBI classifies
2-O-(alpha-D-glucopyranosyl)-D-glyceric acid (CHEBI:62509) as an
alpha-D-glucoside, a glycoside, which is the has_primary_output of GO:0016138
(checked via OLS ancestors, 2026-12-19).

The two GO:0016791 rows differ in action (validator warns). This is
deliberate: the IDA row's own experiment identifies the substrates, so it is
refined (MODIFY); the ARBA/PTN row identifies no substrate and, per the batch H
precedent (ARBA rows are not refined to a specific NTR), is TOO_GENERAL, being
entailed by the existing GO:0050531 kept in this review.

InterPro2GO lines verified in `rules/arba/_interpro2go.txt` (IPR006381 ->
GO:0050531, GO:0051479, GO:0005737). No source defect recorded: the mappings are
correct for much of the MPGP family.

### Gap check: is there a GO term for RHEA:31343?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every `[Term]`
stanza (stanza-aware Python grep; obo-grep.pl not installed).

| query | hits |
|---|---|
| `RHEA:3134[3-6]\b` (RHEA:31343 and directional children) | 0 |
| `EC:3\.1\.3\.85\b` | 0 |
| `glucosyl-?3-phosphoglycerate\|glucosylglycerate` | 3 (GO:0016414 diglucosylglycerate octanoyltransferase, GO:0102547 glucosylglycerate hydrolase, GO:0110068 glucosylglycerate phosphorylase; none is the phosphatase) |
| `RHEA:19309` (mannosyl sibling) | 1 (GO:0050531) |
| `EC:3\.1\.3\.70\b` | 1 (GO:0050531) |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113 aldehyde dehydrogenase (quinone) activity) |

Conclusion: no GO term for glucosyl-3-phosphoglycerate phosphatase.

### Proposal

`glucosyl-3-phosphoglycerate phosphatase activity`, parent GO:0016791
phosphatase activity (is_a chain in the snapshot: GO:0042578 -> GO:0016788 ->
GO:0016787 -> GO:0003824; nothing wrongly inherited), beside the sibling
GO:0050531. exactMatch RHEA:31343 and EC:3.1.3.85. GPG and MPG are distinct
glycosides; neither is_a the other, so siblings. Matches the SSSOM staged name.

## Revision 2026-12-19 (PR review)

The GO:0005737 cytoplasm row was first marked TOO_GENERAL as entailed by the cytosol row. Persephonella marina is a bacterium, and projects/CYTOPLASM.md treats cytoplasm in prokaryotes as informative (the main contrast with membrane, periplasm and outside), never TOO_GENERAL. The row is now ACCEPT, matching the cytosol row and the cytoplasm rows in the sauS and BT_1033 reviews of the same batch.
