# aziB (B4XYB8, 5-methyl-1-naphthoate synthase, Streptomyces sahachiroi) notes

## Session 2026-12-19: new review, RHEA:42836 backing

### Backer choice

B4XYB8 is the entry named in the staged SSSOM comment for RHEA:42836 and is the
right backer: the reaction is in CC CATALYTIC ACTIVITY with experimental
evidence (`Evidence={ECO:0000269|PubMed:18635006}`), the EC number is on the DE
line, and the entry is PE1. The reaction is a multistep summary (five
condensations, three reductions and dehydrations, cyclisation), so the brief's
question about domain architecture matters: the record annotates a ketosynthase
KS3 domain with three active-site residues (181, 316, 356), an acyltransferase
domain (Pfam PF00698 Acyl_transf_1, SMART PKS_AT), a PKS/mFAS dehydratase with
both hotdog folds, a ketoreductase (Pfam PF08659 KR, SMART PKS_KR) and a
C-terminal carrier domain phosphopantetheinylated on Ser-1702. That is a
complete iterative type I PKS module on one chain, so this entry carries the
whole activity and no "contributes to" wording is needed (contrast
genes/GLUOX/adhA in batch K). The only in-trans requirements are the
phosphopantetheinyl transferase that primes the carrier and, possibly, a
thioesterase for release; neither performs a step of the reaction as written.
That is recorded as a suggested experiment rather than asserted.

### Deep research

`just deep-research STREG aziB --provider perplexity` is unavailable in this
environment (the provider is not registered), so no deep-research file exists.
The review is built from the UniProt record (fetched 2026-12-19) and
PMID:18635006, which is cached abstract-only. Nothing was invented to fill the
gap.

### Biology

- Reaction: [source: file:STREG/aziB/aziB-uniprot.txt "Reaction=5 malonyl-CoA + acetyl-CoA + 3 NADPH + 7 H(+) = 5-methyl-1-naphthoate + 5 CO2 + 3 NADP(+) + 6 CoA + 4 H2O;"] (RHEA:42836, EC 2.3.1.236).
- Function: [source: file:STREG/aziB/aziB-uniprot.txt "Polyketide synthase that catalyzes the biosynthesis of the bicyclic aromatic compound 5-methyl-1-naphthoate in the biosynthesis of the antitumor antibiotic azinomycin B."]
- Characterisation: [source: PMID:18635006 "Characterization of AziB as a 5-methyl-naphthoic acid (NPA) synthase showed a distinct selective reduction pattern in aromatic polyketide biosynthesis governed by bacterial iterative type I PKSs."] and [source: PMID:18635006 "Heterologous expression established the PKS-post modification route from 5-methyl-NPA to reach the first building block 3-methoxy-5-methyl-NPA."] The cluster context is [source: PMID:18635006 "Cloning and sequence analysis of the azi gene cluster revealed an iterative type I polyketide synthase (PKS) gene, five nonribosomal peptide synthetases (NRPSs) genes"].
- Naming: Rhea and EC use the anion "5-methyl-1-naphthoate" (ChEBI:78251); the
  paper writes the acid, "5-methyl-naphthoic acid (NPA)". Same compound; the
  proposal follows Rhea and EC and the justification records the difference.
- The PATHWAY line is ECO:0000303 (authors' wording), not experimental evidence,
  so the antibiotic-pathway claim in this review is anchored to the FUNCTION line
  and the paper rather than to PATHWAY.
- No SUBUNIT and no SUBCELLULAR LOCATION line in the record; no transmembrane
  segment, signal peptide or lipid anchor. That is what the plasma membrane row
  is judged against.

### Related reviews checked

- genes/PSEFL/prnA (batch K): GO:0017000 antibiotic biosynthetic process is
  accepted there for a secondary-metabolite enzyme with no pathway-specific GO
  term; the same action and reasoning are used here.
- The repository has no other iterative type I PKS review (grep for
  GO:0016218 returns no gene review using it), so there was no existing
  convention for the polyketide synthase parent to follow; the choice is argued
  from the ontology instead, and the GO:0016218 definition problem is raised as
  a question rather than asserted as a defect against GO.
- genes/BACSU/ugtP (GO:0008194) and genes/METJA/purP (GO:0016874) set the
  precedent for keeping ARBA class rows as non-core instead of modifying them to
  a specific new term; applied here to GO:0016740, GO:0016746 and GO:0016747, and
  in this PR also to the GO:0003824 row of genes/SALMI/KSL2.

### GOA rows (12) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0004312 fatty acid synthase activity | IEA TreeGrafter | MODIFY to NTR (lateral: right chemistry, wrong product) |
| GO:0005737 cytoplasm | IEA TreeGrafter | ACCEPT (soluble PKS; location of the core function) |
| GO:0005886 plasma membrane | IEA TreeGrafter | MARK_AS_OVER_ANNOTATED (no membrane feature; conflicts with the cytoplasm row) |
| GO:0006633 fatty acid biosynthetic process | IEA TreeGrafter | MARK_AS_OVER_ANNOTATED (product is not a fatty acid) |
| GO:0008610 lipid biosynthetic process | IEA ARBA | MARK_AS_OVER_ANNOTATED (product is not a lipid) |
| GO:0016740 transferase activity | IEA InterPro IPR001227 | KEEP_AS_NON_CORE (class-level signature) |
| GO:0016746 acyltransferase activity | IEA InterPro IPR016039 | KEEP_AS_NON_CORE (class-level signature) |
| GO:0016747 acyltransferase activity, transferring groups other than amino-acyl groups | IEA ARBA | KEEP_AS_NON_CORE (ARBA class rule; also the proposed parent) |
| GO:0017000 antibiotic biosynthetic process | IEA ARBA | ACCEPT (core process) |
| GO:0030639 polyketide biosynthetic process | IEA ARBA | ACCEPT (core process) |
| GO:0031177 phosphopantetheine binding | IEA InterPro IPR020806 | KEEP_AS_NON_CORE (carrier domain, Ser-1702) |
| GO:0071770 DIM/DIP cell wall layer assembly | IEA TreeGrafter | MARK_AS_OVER_ANNOTATED (mycobacterial cell-envelope lipids) |

No NEW rows: the only activity to add has no GO term and is the proposal, and
the cellular-component judgement is carried by the accepted cytoplasm row.

No source defects. The three InterPro2GO lines behind the signature rows were
checked in `rules/arba/_interpro2go.txt`:
`IPR001227 Acyl transferase domain superfamily > GO:transferase activity`,
`IPR016039 Thiolase-like > GO:acyltransferase activity` and
`IPR020806 Polyketide synthase-like, phosphopantetheine-binding domain >
GO:phosphopantetheine binding`. All three are correct for this protein, so
nothing is faulted upstream. The four questionable rows are TreeGrafter and ARBA
propagations rather than InterPro mappings; their grounds are given in each
row's `reason`. The misleading PANTHER family name (PTHR43775 FATTY ACID
SYNTHASE) is a family-name artefact of the kind CLAUDE.md warns about, not a
wrong identifier, so no defect is recorded for it either.

### Gap check: is there a GO term for RHEA:42836?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every
`[Term]` stanza (stanza-aware Python grep; obo-grep.pl not installed here).

| query | hits |
|---|---|
| `RHEA:4283[6-9]\b` (RHEA:42836 and its directional children) | 0 |
| `EC:2\.3\.1\.236\b` | 0 |
| `naphthoate` | 10, all menaquinone enzymes (GO:0008935, GO:0046428, GO:0061522) or obsolete naphthalene catabolism terms |
| `5-methyl-1-naph\|methylnaphth` | 5, all obsolete catabolic activities plus GO:0043635 methylnaphthalene catabolic process |
| `name: .*naphth.*synthase` | 1 (GO:0008935 1,4-dihydroxy-2-naphthoyl-CoA synthase activity) |
| `name: .*polyketide synthase` | 4 (GO:0016218 activity; GO:0034081, GO:0034082, GO:0034083 complexes) |
| `^is_a: GO:0016218\b` (children of the polyketide synthase activity term) | 0 |
| `azinomycin` | 0 |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113 aldehyde dehydrogenase (quinone) activity) |

Conclusion: no GO term exists for RHEA:42836, and no azinomycin process term
either, which is why GO:0017000 is used for the pathway role.

### Proposal and the parent question

`5-methyl-1-naphthoate synthase activity`, exactMatch RHEA:42836 and
EC:2.3.1.236, parent GO:0016747 acyltransferase activity, transferring groups
other than amino-acyl groups (the EC 2.3.1.- class term). Ancestors listed from
the snapshot: GO:0016747 is_a GO:0016746 acyltransferase activity, which is_a
GO:0016740 transferase activity, which is_a GO:0003824 catalytic activity. None
would be wrongly inherited. Closest existing sibling: GO:0004312 fatty acid
synthase activity, the analogous multistep EC 2.3.1.85 summary reaction, which
is exactly the right neighbour for a one-polypeptide iterative assembly line.

GO:0016218 polyketide synthase activity was the obvious candidate parent and was
rejected, deliberately and on the record:

- its text definition describes nonribosomal peptide chemistry — "The key
  chain-building reaction, a C-N bond-forming reaction, involves the generation
  of the characteristic peptide bond ... catalyzed by a condensation (C) domain"
  — which is NRPS, not PKS, chemistry;
- its only axiom is `intersection_of: GO:0003824` plus
  `intersection_of: part_of GO:0030639`, making it equivalent to any catalytic
  activity that is part of polyketide biosynthesis, a process-defined grouping
  rather than a chemical genus;
- it has no children.

Putting the new term under it would inherit both problems. The definition issue
is raised in `suggested_questions` for GO to decide, rather than recorded as a
`source_defects` entry: the defect slots are for errors in source records
(UniProt, InterPro, GOA) about this gene, not for an ontology definition.
Definition written in the RHEA left-to-right direction; there is no
PhysiologicalDirection line and the five decarboxylations make the reaction
effectively irreversible.

## Revision 2026-12-19 (PR review): cytoplasm row support

The GO:0005737 cytoplasm row first quoted a KS3 domain feature and the
phosphopantetheinylated serine, which show a working PKS but say nothing about
location. Location inference for this row: the record has no SUBCELLULAR
LOCATION line and no TRANSMEM, SIGNAL or LIPID feature, the protein is a single
soluble-type multidomain PKS chain, and its substrates (acetyl-CoA,
malonyl-CoA, NADPH) are cytoplasmic metabolites, so in this bacterium the
cytoplasm is the expected compartment. This is an inference from the record and
the chemistry, not an assay. A quick Kyte-Doolittle scan (window 19) was also
tried and was inconclusive: it finds one hydrophobic stretch near residues
200-220, inside the KS3 domain (10..433), which a hydropathy scan cannot
distinguish from a buried domain core, so it is not used as evidence either way.

