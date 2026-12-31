# hppE (Q56185, (S)-2-hydroxypropylphosphonic acid epoxidase, Streptomyces wedmorensis) notes

## Session 2026-12-17: new review, RHEA:10808 backing

### Backer choice

Q56185 is the entry named in the staged SSSOM comment for RHEA:10808 and is the
right backer: it is the only reviewed entry carrying RHEA:10808 with experimental
evidence (ECO:0000269 PubMed:16015285 on the CC CATALYTIC ACTIVITY line), it is
the enzyme of the original fosfomycin producer, and it is the subject of the
structural and mechanistic literature (PDB entries from PMID:16015285,
PMID:16186494 and PMID:21682308).

### Which reaction is RHEA:10808?

RHEA:10808 is the **peroxidase** reaction:
`(S)-2-hydroxypropylphosphonate + H2O2 = (1R,2S)-epoxypropylphosphonate + 2 H2O`
(Rhea, fetched 2026-12-17), EC 1.11.1.23, which is a transferred entry from the
old EC 1.14.19.7 (ExPASy, fetched 2026-12-17: "Formerly EC 1.14.19.7"). The
reclassification follows the demonstration that H2O2, not O2, is the cosubstrate:
[source: PMID:24114783 "We show here that the preferred cosubstrate is actually H2O2 and that HppE therefore almost certainly uses an iron(IV)-oxo complex as the H• abstractor."] and [source: PMID:24114783 "The ability of catalase to suppress the HppE activity previously attributed to its direct utilization of O2 implies that reduction of O2 and utilization of the resultant H2O2 were actually operant."]
ExPASy EC 1.11.1.23 states the same: "Contains non heme iron that forms a
iron(IV)-oxo (ferryl) complex with hydrogen peroxide, which functions as a proton
abstractor from the substrate."

The proposed definition is therefore written for the H2O2 reaction, and the
proposed parent is in the peroxidase branch (EC 1.11.-.-), not in GO:0016717
(EC 1.14.19.-), which is where the gene's existing IDA row sits. UniProt's own CC
FUNCTION and CC SIMILARITY still describe HppE as a "non-heme-dependent
dioxygenase" / "non-heme iron-dependent dioxygenase family" while the CATALYTIC
ACTIVITY line already carries the peroxidase reaction and EC 1.11.1.23; that
internal inconsistency is recorded as a source defect on the UniProt reference.

### Biology

- Reaction and pathway position: [source: PMID:24114783 "The epoxide of Fos is installed in the last step of its biosynthesis by the non-heme-iron(II) enzyme, (S)-2-hydroxypropyl-1-phosphonate (S-HPP) epoxidase (HppE), which mediates an unusual 1,3-dehydrogenation of the secondary alcohol in the substrate to form the new carbon-oxygen bond of the three-membered ring (3)."]
- Structure and metal: [source: PMID:16015285 "hydroxypropylphosphonic acid epoxidase, which represents a new subfamily of non-haem mononuclear iron enzymes"], six
  structures including substrate-Fe(II) complexes. UniProt: binds 1 Fe(2+) per
  subunit (ECO:0000269 PMID:16015285); homotetramer (ECO:0000269 three papers).
- Two-domain architecture with an N-terminal HTH: [source: PMID:16186494 "The C-terminal or catalytic domain has the cupin fold that binds a divalent cation, whereas the N-terminal domain carries a helix-turn-helix motif with putative DNA-binding helices positioned 34 A apart."] and [source: PMID:16186494 "The structure of HPPE serves as a model for numerous proteins, of ill-defined function, predicted to be transcription factors but carrying a cupin domain at the C terminus."] The HTH is explicitly described as putative; there is no evidence
  of DNA binding or transcriptional regulation by HppE.
- Regiospecificity: [source: PMID:21682308 "Additionally, the enzyme converts the R-enantiomer of the substrate (R-HPP) to 2-oxo-propylphosphonic acid."] An in
  vitro activity on the non-physiological enantiomer; not annotated.
- Pathway identity: UniProt CC MISCELLANEOUS, "HppE is involved in fosfomycin
  biosynthesis after divergence of the 2 pathways" (ECO:0000305 PMID:19516340).
  PMID:19516340 is about the phosphinothricin pathway enzyme PhpD/HEP
  dioxygenase, not about HppE: [source: PMID:19516340 "during phosphinothricin tripeptide biosynthesis 2-hydroxyethylphosphonate (HEP) is converted to hydroxymethylphosphonate (HMP)"].
- Genes: the four fosfomycin biosynthetic genes of S. wedmorensis were cloned as
  a cluster [source: PMID:7500951 "The biosynthetic pathway for production of the antibiotic fosfomycin by Streptomyces wedmorensis consists of four steps including the formation of a C-P bond and an epoxide."]

### Deep research

`just deep-research STRWE hppE --provider perplexity` is unavailable in this
environment (the provider is not registered). `--provider asta` ran but returned
20 papers unrelated to this gene, so the output was discarded and no
deep-research file is kept. This review is built from the UniProt record (fetched
2026-12-17) and the cited primary papers; PMID:24114783, PMID:19516340 and
PMID:21682308 are cached with full text, the rest abstract-only.

### Related reviews checked

- Fosfomycin-resistance enzymes in the repo (genes/STAAT/fosB, genes/BACCR/fosB,
  genes/PRORE/fosA3) act on the finished antibiotic and share no terms with its
  biosynthesis; genes/PSEPK/murA and genes/ECOLI/murA are the drug's target. No
  shared terms to keep consistent.
- genes/POPTR/CYN: the same InterPro lambda-repressor-like DNA-binding domain
  superfamily mapping (IPR010982 -> GO:0003677) was marked over-annotated for an
  enzyme whose N-terminal domain shares that fold. The same action is used here.
- No other review in the repository covers a phosphonate-tailoring oxygenase or
  an HppE-like cupin.

### GOA rows (10) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0003677 DNA binding | IEA InterPro:IPR010982 | MARK_AS_OVER_ANNOTATED (fold-based; HTH is "putative"; precedent genes/POPTR/CYN) |
| GO:0003700 DNA-binding transcription factor activity | IEA TreeGrafter PTN005321183 | REMOVE (over-propagation from a transcription-regulator family) |
| GO:0005829 cytosol | IEA TreeGrafter PTN005321183 | ACCEPT (soluble tetramer, no signals, cytoplasmic phosphonate substrate) |
| GO:0006355 regulation of DNA-templated transcription | IEA TreeGrafter PTN005321183 | REMOVE (same propagation) |
| GO:0008198 ferrous iron binding | IDA PMID:16015285 | ACCEPT (catalytic Fe(II)) |
| GO:0008198 ferrous iron binding | IEA ARBA00092715 | ACCEPT (same claim, same action) |
| GO:0016491 oxidoreductase activity | IEA ARBA00028747 | KEEP_AS_NON_CORE (ARBA class-level) |
| GO:0016717 oxidoreductase activity ... reduction of molecular oxygen to two molecules of water | IDA PMID:16015285 | MODIFY -> NTR; source defect (EC 1.14.19.7 reclassified to EC 1.11.1.23) |
| GO:0051289 protein homotetramerization | IDA PMID:16015285 | KEEP_AS_NON_CORE |
| GO:1901766 L-phosphinothricin biosynthetic process | IDA PMID:16015285 | MODIFY → GO:0017000 (lateral correction; cited paper cached abstract-only, so not removed); source defect (wrong pathway: HppE acts in fosfomycin biosynthesis, after the pathways diverge) |

GO:0017000 antibiotic biosynthetic process reaches the gene as the MODIFY
replacement of the GO:1901766 row (GO has no fosfomycin biosynthetic process
term). Revision 2026-12-18: the separate NEW IC GO:0017000 row was dropped as
redundant once the phosphinothricin row became a MODIFY rather than a REMOVE.

InterPro2GO line verified in `rules/arba/_interpro2go.txt`:
`InterPro:IPR010982 Lambda repressor-like, DNA-binding domain superfamily >
GO:DNA binding ; GO:0003677`. The mapping is reasonable for the superfamily as a
whole (it is a DNA-binding fold), so no source defect is recorded against it,
matching genes/POPTR/CYN, which also recorded none; the problem is its
application to a cupin enzyme whose HTH is unverified, which the action records.
No other review in genes/ records a defect on IPR010982 or on PTHR46797.

### Gap check: is there a GO term for RHEA:10808?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every `[Term]`
stanza (stanza-aware Python grep; obo-grep.pl not installed).

| query | hits |
|---|---|
| `RHEA:1080[89]\b\|RHEA:1081[01]\b` (RHEA:10808 and its directional children) | 0 |
| `EC:1\.11\.1\.23\b\|EC:1\.14\.19\.7\b` (new and old EC) | 0 |
| `hydroxypropylphosphon` | 2, both obsolete fosfomycin-resistance ligase terms (GO:0034797, GO:0034798) |
| `epoxypropylphosphon` | 0 |
| `fosfomycin` | 2 (the same two obsolete terms) |
| `^name: .*epoxidase` | 22, all on other substrates (squalene, zeaxanthin, anandamide, violaxanthin de-epoxidase...) |
| POSITIVE CONTROL `EC:1\.11\.1\.6\b` | 1 (GO:0004096 catalase activity) |
| control `^is_a: GO:0004601\b` | 20 existing peroxidase children |
| parent check `^id: GO:0016684$` / `GO:0004601` | GO:0004601 peroxidase activity is_a GO:0016684 (EC 1.11.-.-), which is_a GO:0016491 |

Conclusion: no GO term for the HppE reaction under either EC number. The gene's
existing GO:0016717 row sits under the old EC 1.14.19.- class, which the EC
reclassification has superseded.

### Proposal

`(S)-2-hydroxypropylphosphonic acid epoxidase activity`, parent GO:0004601
peroxidase activity (checked in the obo snapshot: GO:0004601 xref EC:1.11.1-,
is_a GO:0016684 and GO:0016209; its 20 existing children are the per-substrate
peroxidases, so the new term sits beside them), exactMatch RHEA:10808 and
EC:1.11.1.23. Matches the SSSOM staging comment for RHEA:10808, with the
definition written for the H2O2 reaction in the RHEA left-to-right direction
(UniProt records no PhysiologicalDirection line for this reaction; the biological
direction is epoxide formation). Rhea and UniProt write the substrate
"(S)-2-hydroxypropylphosphonate" while the protein name and EC use the acid form
"(S)-2-hydroxypropylphosphonic acid"; the name follows EC and the definition
follows the Rhea species, which is noted in the justification.
