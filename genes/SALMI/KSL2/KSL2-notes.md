# KSL2 (H6VLG5, ent-13-epi-manoyl oxide synthase, Salvia miltiorrhiza) notes

## Session 2026-12-19: new review, RHEA:18721 backing

### Backer choice

H6VLG5 is the entry named in the staged SSSOM comment for RHEA:18721 and is the
only reviewed entry carrying the reaction. It is the right backer: the reaction
appears in CC CATALYTIC ACTIVITY with experimental evidence
(`Evidence={ECO:0000269|PubMed:26077765}`) together with a
`PhysiologicalDirection=left-to-right` line (RHEA:18722, same evidence), the EC
number on the DE line carries the same ECO:0000269, and the entry is PE1. The
enzyme acts as a single-subunit class I diterpene synthase, so there is no
complex-contribution question: it carries the activity alone (the class II
partner SmCPS4 makes the substrate in a separate, prior reaction, and is not a
subunit).

### Deep research

`just deep-research SALMI KSL2 --provider perplexity` is unavailable in this
environment (the provider is not registered), so no deep-research file exists
for this gene. The review is built from the UniProt record (fetched 2026-12-19)
and the two cited papers. PMID:26077765 is cached abstract-only; PMC lists
PMC4634056 for it but PMC serves no full text, and the Europe PMC full-text
endpoint returned a server error, so only the abstract was read. PMID:22291132
is cached with full text.

### Biology

- Reaction: [source: file:SALMI/KSL2/KSL2-uniprot.txt "Reaction=ent-8alpha-hydroxylabd-13-en-15-yl diphosphate = ent-13-epi-manoyl oxide + diphosphate;"] (RHEA:18721,
  EC 4.2.3.186, ECO:0000269 PubMed:26077765).
- Function: [source: file:SALMI/KSL2/KSL2-uniprot.txt "Catalyzes the conversion of ent-8alpha-hydroxylabd-13-en-15-yl diphosphate to ent-13-epi-manoyl oxide"]
  and [source: file:SALMI/KSL2/KSL2-uniprot.txt "Involved in diterpenoid biosynthesis"].
- Pathway assignment in the species: [source: PMID:26077765 "the unique production of ent-13-epi-manoyl oxide by SmCPS4 and S. miltiorrhiza kaurene synthase-like2 in floral sepals"]. The same abstract assigns the hormone branch elsewhere:
  [source: PMID:26077765 "The conserved SmCPS5 is involved in gibberellin plant hormone biosynthesis."] That pair of statements is what makes the TreeGrafter
  gibberellin row an over-annotation for this gene.
- Metal dependence: [source: file:SALMI/KSL2/KSL2-uniprot.txt "The Asp-Asp-Xaa-Xaa-Asp/Glu (DDXXD/E) motif is important for the catalytic activity, presumably through binding to Mg(2+)."] UniProt records the DDXXD motif at 550-554 and three
  Mg(2+) sites per subunit, by similarity to UniProtKB:Q40577 (ECO:0000250).
- Location: [source: file:SALMI/KSL2/KSL2-uniprot.txt "SUBCELLULAR LOCATION: Plastid, chloroplast"], with TRANSIT 1..49 "Chloroplast" (ECO:0000255). No imaging
  experiment exists for this protein; the location is prediction-level but
  agrees with the plastidial upstream pathway.
- Gene identification and expression: [source: PMID:22291132 "while the levels of SmKSL2 are similar in all of the tissues analysed"]. That paper reports no assay and
  the gene model it describes is partial; the entry's SEQUENCE CAUTION flags
  AEZ55689.1 as an erroneous gene model prediction. No `gene_model_issues` entry
  is added, because the caution concerns a superseded submission rather than the
  reviewed sequence (version 2, 811 aa) itself.

### Related reviews checked

- genes/ARATH/GA2 (ent-kaurene synthase) and genes/ARATH/GA1 (ent-copalyl
  diphosphate synthase): the generic terpene-synthase rows are handled the same
  way here. GA2 MODIFIES its GO:0010333 and GO:0016829 IEA rows to the specific
  synthase term and keeps GO:0000287 as non-core; this review does the same,
  with the proposed term in place of an existing one. Where this review differs:
  GA2 modifies GO:0016102 diterpenoid biosynthetic process to GO:0009686
  gibberellin biosynthetic process, which is right for a committed gibberellin
  enzyme; KSL2's product is not a gibberellin precursor, so GO:0016102 is kept
  (accepted) and the gibberellin row is marked over-annotated instead. Both
  reasons say so explicitly.
- genes/ORYSJ/CPS4 and genes/ARTAN/CASC125 were read for the same family
  conventions (chloroplast rows accepted, magnesium binding non-core); nothing
  conflicts.

### GOA rows (8) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0000287 magnesium ion binding | IEA InterPro/PANTHER | KEEP_AS_NON_CORE (cofactor binding; GA2 precedent) |
| GO:0003824 catalytic activity | IEA ARBA00027533 | KEEP_AS_NON_CORE (ARBA class rule; ugtP/purP precedent) |
| GO:0009507 chloroplast | IEA SubCell/PANTHER | ACCEPT (transit peptide, plastidial pathway) |
| GO:0009686 gibberellin biosynthetic process | IEA TreeGrafter | MARK_AS_OVER_ANNOTATED (node is kaurene synthase; SmCPS5 carries the GA role) |
| GO:0010333 terpene synthase activity | IEA InterPro/PANTHER | MODIFY to NTR |
| GO:0016102 diterpenoid biosynthetic process | IEA InterPro/PANTHER | ACCEPT (process of the core function) |
| GO:0016114 terpenoid biosynthetic process | IEA InterPro/UniPathway | TOO_GENERAL (entailed by the accepted GO:0016102 row) |
| GO:0016829 lyase activity | IEA InterPro | MODIFY to NTR |

No NEW rows: the only activity worth adding has no GO term and is the proposal;
no location beyond the chloroplast is resolvable. No source defects: the
InterPro2GO lines behind these rows were checked in
`rules/arba/_interpro2go.txt` and all five (IPR001906, IPR005630, IPR036965,
IPR044814, IPR050148) map to terms that are true of this protein
(terpene synthase activity, lyase activity, magnesium ion binding, diterpenoid
and terpenoid biosynthetic process). The gibberellin row is a TreeGrafter
propagation, not an InterPro mapping, so no defect is recorded against a
mapping file; the ground is stated in the row's `reason`.

### Gap check: is there a GO term for RHEA:18721?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every
`[Term]` stanza (stanza-aware Python grep; obo-grep.pl not installed here).

| query | hits |
|---|---|
| `RHEA:1872[1-4]\b` (RHEA:18721 and its directional children) | 0 |
| `EC:4\.2\.3\.186\b` | 0 |
| `manoyl oxide` | 1 (GO:0062206 manoyl oxide synthase activity) |
| `epi-manoyl` | 0 |
| `hydroxylabd` | 0 |
| `name: .*(kaurene\|labdadienyl\|copalyl\|ent-.*) synthase` | 7 (ent-kaurene, ent-copalyl diphosphate, ent-cassa-12,15-diene, ent-sandaracopimaradiene, ent-isokaurene, ent-pimara-8(14),15-diene, ent-pimara-9(11),15-diene synthase activities) |
| `^is_a: GO:0010333\b` (existing children of the proposed parent) | 11 |
| `^is_a: GO:0062206\b` | 0 |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113 aldehyde dehydrogenase (quinone) activity) |

Conclusion: no GO term exists for RHEA:18721. GO:0062206 manoyl oxide synthase
activity is the nearest term and is a sibling, not a fit: its definition is
"Catalysis of the reaction: 8-hydroxycopalyl diphosphate = (13R)-manoyl oxide +
diphosphate." (RHEA:54516, EC 4.2.3.190), a different substrate (normal rather
than ent labdane series) and a different product stereochemistry.

### Proposal

`ent-13-epi-manoyl oxide synthase activity`, parent GO:0010333 terpene synthase
activity, exactMatch RHEA:18721 and EC:4.2.3.186. Parent checked in the
snapshot: GO:0010333 is_a GO:0016838 carbon-oxygen lyase activity, acting on
phosphates, which is_a GO:0016835, which is_a GO:0016829 lyase activity, which
is_a GO:0003824 catalytic activity. None of those would be wrongly inherited.
GO:0062206's placement directly under GO:0016838 (one level higher) is noted in
the justification and raised as a question rather than changed here. Definition
written in the RHEA left-to-right direction, matching the entry's
PhysiologicalDirection line.
