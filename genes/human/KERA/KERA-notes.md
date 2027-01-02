# KERA (keratocan, UniProtKB:O60938) — research notes

Branch `human-no-exp-go-batch13`. Reviewed against GOA snapshot `KERA-goa.tsv`
(QuickGO fetch bundled with this gene folder) and UniProt entry version 209
(04-NOV-2026).

## 1. What the entry is

- 352-residue precursor, cleaved signal peptide 1..20, mature chain 21..352;
  mass read off the entry's own SQ line, not from a paper
  [source: file:human/KERA/KERA-uniprot.txt "SEQUENCE   352 AA;  40509 MW;"].
- LRRNT cap at 33..71 plus ten annotated leucine-rich repeats (LRR 1..10,
  residues 72..304), three disulfides, and four N-glycosylation sites. Two of
  them, Asn93 and Asn167, are annotated as keratan-sulfate-bearing
  [source: file:human/KERA/KERA-uniprot.txt "N-linked (GlcNAc...) (keratan sulfate) asparagine"].
  Both KS features carry ECO:0000250 (by similarity); only Asn298, a plain
  N-glycan found in human plasma, carries experimental evidence
  (`ECO:0000269|PubMed:16335952`). The three disulfide bonds are transferred
  from bovine decorin (`ECO:0000250|UniProtKB:P21793`), i.e. from a class I
  paralogue, not from a keratocan.
- Class II SLRP by UniProt's own similarity note
  [source: file:human/KERA/KERA-uniprot.txt "Belongs to the small leucine-rich proteoglycan (SLRP)"],
  and subgroup B (with PRELP) in the proteoglycan nomenclature review
  [source: PMID:25701227 "Subgroup A includes fibromodulin and lumican, subgroup B harbors PRELP and keratocan, and subgroup C includes osteoadherin."].
- PANTHER family PTHR45712 (Small Leucine-Rich Proteoglycans), subfamily
  PTHR45712:SF13 KERATOCAN. The family's representative-entry table lists four
  keratocans: human O60938 (352 aa), mouse O35367 (351 aa), chicken O42235
  (353 aa), bovine O62702 (352 aa)
  (`interpro/panther/PTHR45712/PTHR45712-entries.csv`). Mouse Kera is
  `MGI:MGI:1202398` / `UniProtKB:O35367`, verified through the EBI proteins
  API cross-references.
- Residue identities used below were read off the entry's own SQ block, not
  from the papers: F125, Q174, T215, I225, N247 and S307 are all as reported.

## 2. The GOA picture

`KERA-goa.tsv` holds 22 rows, counted with `tail -n +2 ... | wc -l`. Every one
of them is `cellular_component`: there is no molecular-function and no
biological-process row at all, and no ND row either. By term (`cut -f5 | sort |
uniq -c`):

| term | rows | evidence |
|---|---|---|
| GO:0005796 Golgi lumen | 13 | 13 Reactome TAS, 13 distinct reaction ids |
| GO:0005576 extracellular region | 3 | 1 IBA (GO_REF:0000033), 2 Reactome TAS |
| GO:0043202 lysosomal lumen | 3 | 1 IEA (ARBA00029034), 2 Reactome TAS |
| GO:0140150 gel phase of interstitial matrix | 2 | 1 IEA (ARBA00096892), 1 TAS PMID:25701227 |
| GO:0031012 extracellular matrix | 1 | 1 NAS PMID:10802664 |

By evidence code (`cut -f9 | sort | uniq -c`): 18 TAS, 2 IEA, 1 IBA, 1 NAS.
Of the 18 TAS rows, 17 are Reactome and 1 is PMID:25701227 (13 Golgi lumen +
2 extracellular region + 2 lysosomal lumen = 17). `sort | uniq -d` over the
data rows returns nothing, so there is no byte-identical duplicate row and no
DUPLICATE_ASSERTION defect is filed.

The 17 Reactome TAS rows cite 15 distinct reaction ids (R-HSA-2046180 and
R-HSA-2046239 each appear twice, once for a lumen term and once for
extracellular region). Nine of the 15 have a cached entry under `reactome/`
(R-HSA-2025723, R-HSA-2025724, R-HSA-2046222, R-HSA-2046265, R-HSA-2046298,
R-HSA-3656230, R-HSA-3656269, R-HSA-9035949, R-HSA-9035950); six do not
(R-HSA-1793217, R-HSA-2046175, R-HSA-2046180, R-HSA-2046239, R-HSA-2046285,
R-HSA-3656258). Nothing is quoted from the six with no cached file. The two
pathway-level ids in the entry's own `DR Reactome` lines, R-HSA-2022854
(keratan sulfate biosynthesis) and R-HSA-2022857 (keratan sulfate
degradation), are both cached and are quoted instead where a narrative is
needed.

### Ancestry (QuickGO, `relations=is_a,part_of`)

Fetched per gene from
`https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3Annnnnnn/ancestors?relations=is_a,part_of`:

- GO:0140150 → GO:0005614, GO:0031012, GO:0030312, GO:0005576, GO:0110165, GO:0005575
- GO:0031012 → GO:0030312, GO:0005576, GO:0110165, GO:0005575
- GO:0005576 → GO:0110165, GO:0005575

So the three extracellular rows on this gene form a strict is_a/part_of chain:
`GO:0005576 ⊃ GO:0031012 ⊃ GO:0005614 ⊃ GO:0140150`. GO:0043202 sits under
GO:0005764 lysosome and GO:0005796 under GO:0005794 Golgi apparatus; neither
root organelle term is on the gene, so `projects/ORGANELLES.md` rule 7's
"keep the root, add the sub-compartment" frame never opens here — there is no
root row to keep.

## 3. Primary literature

### Human genetics: cornea plana 2 (CNA2)

- The founding paper. 47 patients; 46 Finnish homozygous for a founder
  missense allele, one American homozygous for a truncating allele
  [source: PMID:10802664 "Here we report mutations in KERA in 47 CNA2 patients: 46"]
  [source: PMID:10802664 "homozygous for a mutation leading to a premature stop codon that truncates the"].
  Cached abstract only (`full_text_available: false`), so every quote from it
  is from the abstract. The same paper is the one sentence GOA uses for the
  NAS extracellular-matrix row
  [source: PMID:10802664 "Specialized collagens and small leucine-rich proteoglycans (SLRPs) interact to"].
- A second family: a novel substitution at codon 215, at the start of a
  conserved LRR motif, with the authors' own mechanistic reading
  [source: PMID:11726611 "Normal corneal function is dependent on the regular spacing of"].
  Abstract only.
- p.(Ile225Thr) in a Turkish family, with 3D modelling of all the missense
  alleles
  [source: PMID:26099342 "All the four known missense mutations, including the variation found in this family, affect the conserved residues of the leucine rich repeat domain of keratocan."].
  Full text cached.
- p.Phe125del (c.371_373delTCT) in an Indian patient with primary
  angle-closure glaucoma
  [source: PMID:25967529 "mutation was a 3 base-pair deletion (c.371_373delTCT), leading to the loss of a"].
  Abstract only. Phe125 falls inside annotated LRR 3 (122..142).
- UniProt records only two of these alleles as VARIANT features (T215K from
  PMID:11726611 and N247S from PMID:10802664). p.Phe125del, p.Ile225Thr, the
  Q174X nonsense allele named in PMID:25701227 and p.Ser307Cys from
  PMID:24879339 are not in the entry. Filed as a MISSING_STATEMENT defect
  against UNIPROT on the GO:0031012 row.

### Mouse knockout: structure, not transparency

- `Kera-/-` mice keep a clear cornea but have a thinner stroma, a narrower
  cornea–iris angle, larger collagen fibril diameters and disordered fibril
  packing
  [source: PMID:12665512 "Mice lacking keratocan have normal corneal"]
  [source: PMID:12665512 "Kera-/- mice have larger stromal fibril diameters and less organized packing of"]
  [source: PMID:12665512 "Keratocan thus plays a unique role in maintaining the appropriate"].
  Abstract only (`full_text_available: false`).
- The fibril phenotype was reproduced by a different method, low-angle
  synchrotron X-ray scattering, which also showed wider centre-to-centre
  spacing and reduced nearest-neighbour order
  [source: PMID:14667839 "We found that keratocan-deficient mice had corneal collagen fibrils with significantly larger diameters than those in wild-type littermates."].
  Abstract only, same mouse line and two shared authors, so this is a
  methodological rather than a fully independent replication.
- The paralogue control that the brief asks for is in this same paper: losing
  keratocan does not change the other corneal SLRPs
  [source: PMID:12665512 "The expression levels of other SLRP members including lumican, decorin,"],
  so the fibril phenotype is keratocan's own and not a secondary lumican or
  fibromodulin effect.
- The nomenclature review restates the same result and is the TAS source GO
  used
  [source: PMID:25701227 "indicating a role for keratocan in maintaining proper corneal structure"].
- This matters for UniProt's FUNCTION line, which still hedges toward
  transparency
  [source: file:human/KERA/KERA-uniprot.txt "May be important in developing and maintaining corneal"].
  Mouse transparency is normal at 12 months; the robust phenotype is corneal
  shape and stromal architecture. Filed as an OUTDATED_STATEMENT CHECK against
  UNIPROT.

### The one directly measured interaction: CXCL1/KC

- In LPS keratitis, KC co-immunoprecipitates keratocan and lumican from mouse
  corneal extracts
  [source: PMID:17911102 "Fig. 6 shows the presence of keratocan core protein"],
  and keratanase digestion does not change the size of the precipitated band
  [source: PMID:17911102 "This finding indicates that the binding of KC is"]
  [source: PMID:17911102 "These results demonstrate that KC specifically binds keratocan and lumican core protein"].
  Full text cached (`full_text_available: true`), so these are Results, not
  abstract.
- What the experiment shows and does not show: it is a co-IP from whole mouse
  cornea after high-stringency washing (5 M NaCl, 0.1% SDS) plus a keratanase
  control. That settles which moiety carries the interaction — the core
  protein, not the keratan sulfate chains — and argues for directness, but no
  purified-protein assay and no affinity was measured, and the whole series is
  mouse.
- Both knockouts lose neutrophil recruitment, with lumican the stronger of the
  two; the authors are explicit about that ordering, which is the brief's
  paralogue caution in its sharpest form.

### Other tissues and disease associations

- Keratocan protein is raised in keratoconus stroma specifically
  [source: PMID:11683372 "keratocan mRNA transcript and protein"]. Human,
  protein level, abstract only.
- Non-ocular expression: skin, tendon, cartilage, striated muscle, osteoblasts,
  and short unsulfated polylactosamine rather than sulfated KS outside cornea
  [source: PMID:25701227 "Keratocan is expressed in organs other than the ocular system"].
  UniProt adds trachea and low-level intestine, skeletal muscle, ovary, lung
  and putamen
  [source: file:human/KERA/KERA-uniprot.txt "Also detected in trachea, and in low levels,"].
- A rare KERA variant, p.Ser307Cys, segregates with autosomal dominant
  premature atherosclerosis in one 4-generation kindred, and KERA protein is
  found in plaque but not healthy artery
  [source: PMID:24879339 "KERA, a proteoglycan protein, was expressed in lipid-rich areas of human"].
  Full text cached. One pedigree, one variant, no functional assay: not used
  for any annotation here.
- The gene-structure paper adds nothing functional beyond the inference from
  restricted expression
  [source: PMID:10565548 "This evolutionary conservation between the keratocan proteins as well as the"].

## 4. The IBA row and the PANTHER node

The single IBA row (GO:0005576, `is_active_in`, GO_REF:0000033, GO_Central,
dated 20260530) cites node `PANTHER:PTN002542430` and fifteen seeds. The
committed PAINT extract `interpro/panther/PTHR45712/PTHR45712-paint.tsv` holds
one line for that node and term; its seed list was compared item by item with
the GOA WITH/FROM column and the two sets are identical (15 ids each, no
additions and no drops), and both carry the same date, 20260530, so the
extract does not post-date the row here. Seeds resolved:

| seed | gene | organism | how resolved |
|---|---|---|---|
| MGI:MGI:109347 | Lum | mouse | NCBI eutils gene |
| MGI:MGI:1350918 | Omd | mouse | NCBI eutils gene |
| MGI:MGI:1913945 | Aspn | mouse | NCBI eutils gene |
| MGI:MGI:1918686 | Flrt3 | mouse | NCBI eutils gene |
| MGI:MGI:2685352 | Podnl1 | mouse | NCBI eutils gene |
| MGI:MGI:3026647 | Flrt1 | mouse | NCBI eutils gene |
| MGI:MGI:3603594 | Flrt2 | mouse | NCBI eutils gene |
| MGI:MGI:88158 | Bgn | mouse | NCBI eutils gene |
| RGD:61895 | Dcn | rat | NCBI eutils gene |
| RGD:619769 | Fmod | rat | NCBI eutils gene |
| UniProtKB:P07585 | DCN | human | EBI proteins API |
| UniProtKB:P21793 | DCN | bovine | EBI proteins API |
| UniProtKB:P51884 | LUM | human | EBI proteins API |
| UniProtKB:Q7Z5L7 | PODN | human | EBI proteins API |
| UniProtKB:Q9BXN1 | ASPN | human | EBI proteins API |

Keratocan is not itself a seed — it has no experimental GO annotation in any
species. The family review `interpro/panther/PTHR45712/PTHR45712-review.yaml`
assesses this node as UNRESOLVED, not SOUND and not FAMILY_WIDE, on the
grounds that all fifteen seeds sit in one branch below the node and the
protostome daughter is untested. No row in this review removes or overrules
the node, so no `GENE-phylo.yaml` quote is required; the family/gene
cross-check (`python -m ai_gene_review.validation.family_gene_crosscheck
interpro/panther/PTHR45712/PTHR45712-review.yaml`) reports 0 conflicts.
`just phylo` could not be run: `data.pantherdb.org` is blocked in this
environment, and no `KERA-phylo.yaml` exists.

## 5. Verdicts and why

- **GO:0140150 gel phase of interstitial matrix (IEA + TAS) → ACCEPT.** The
  term's own definition names the class
  (QuickGO: "Hydrogel filling the interstitial extracellular matrix space.
  Composed of proteoglycans such as hyaluronan and lectin-binding
  proteoglycans, SPOCK proteoglycans and small leucin-rich proteoglycan
  (SLRP)."), and keratocan is a keratan-sulfate-substituted SLRP
  [source: PMID:25701227 "It contains three chains of KS, a highly-sulfated linear polymer of N-acetyl-lactosamine"],
  so the hydrated glycosaminoglycan phase is where its chains sit. Fifteen other
  proteoglycan gene reviews exist in this repository (counted with a YAML
  parser over `genes/human/*/*-ai-review.yaml` on 2026-12-31: ACAN, ASPN, DCN,
  EPYC, HAPLN1, HAPLN2, HAPLN3, HAPLN4, NYX, PODN, PODNL1, SPOCK1, SPOCK2,
  SPOCK3, TSKU). Eleven of them
  carry a verdict on GO:0140150 — twelve reviews including KERA's own — and they
  split on exactly that feature:
  ACAN ACCEPTs both of its rows; ASPN, TSKU, SPOCK3, HAPLN2 and HAPLN4 mark
  theirs over-annotated and PODNL1 marks its single row over-annotated; NYX
  REMOVEs both; PODN, HAPLN1 and HAPLN3 MODIFY theirs. DCN, EPYC,
  SPOCK1 and SPOCK2 have no row on the term. ASPN has no glycosaminoglycan
  attachment site, TSKU and NYX are non-canonical class IV members, the
  podocans are class V, and the SPOCKs and the HAPLN link proteins are not
  SLRPs at all — which is why adding HAPLN2, HAPLN3 and HAPLN4 to the cohort
  changes no part of the argument;
  keratocan carries KS in cornea and polylactosamine elsewhere, so it falls on
  the ACAN side. ACAN is also the only keratan-sulfate-substituted core protein
  besides keratocan with a review here.
- **GO:0031012 extracellular matrix (NAS) → ACCEPT.** The NAS reference is an
  author statement in the founding paper, and human keratocan protein is in
  cornea at protein level
  [source: file:human/KERA/KERA-uniprot.txt "TISSUE SPECIFICITY: Cornea (at protein level) (PubMed:10802664,"].
- **GO:0005576 extracellular region (IBA + 2 Reactome TAS) → TOO_GENERAL on
  all three rows.** True, not disputed, but the gene asserts two is_a/part_of
  descendants of it (checked in QuickGO, above), and the term's definition is
  "The space external to the outermost structure of a cell." — it does not
  distinguish a matrix-resident structural proteoglycan from a soluble
  secreted ligand, which is the imprecise-on-its-own case the 2026-11-14
  maintainer ruling reserves the action for. The same action is already used
  for this term in this family: the podocan review marks its IBA and IDA
  extracellular-region rows TOO_GENERAL. MODIFY was considered and rejected:
  the aggrecan review refines the R-HSA-2046180 row to GO:0031012 on the
  strength of the reaction's own narrative, but that reaction has no cached
  entry here, so this review cannot read the evidence a MODIFY would have to
  rest on. One action for all three rows avoids a mixed-action warning.
- **GO:0005796 Golgi lumen (13 Reactome TAS) → KEEP_AS_NON_CORE.** Each row is
  one keratan-sulfate biosynthesis or defective-enzyme reaction in which the
  keratocan core protein is the acceptor; the cached entries name
  `UniProt:O60938 KERA` in their participant lists. Rule 7 of
  `projects/ORGANELLES.md` is explicit that "A biosynthetic ER pool stays
  `KEEP_AS_NON_CORE` when there is direct evidence on the gene itself or the
  endogenous protein is seen in its native cell; a synthesis row whose source
  shows only transit, or retention of an overexpressed or mutant protein, is
  `MARK_AS_OVER_ANNOTATED`." The first half of that test is **not** met: no
  assay images keratocan in a Golgi. The rows are nonetheless kept as non-core
  rather than marked over-annotated because this is not bare transit — the
  protein's defining keratan sulfate chains are built onto it in that lumen,
  which the entry itself records as two KS-bearing asparagines, so the
  compartment follows from the chemistry performed on this protein. This is
  also how the one other keratan-sulfate core protein reviewed in this corpus
  treats the same reaction ids.
- **GO:0043202 lysosomal lumen (IEA + 2 Reactome TAS) → KEEP_AS_NON_CORE**, on
  the same reasoning in the catabolic direction
  [source: Reactome:R-HSA-2022857 "Keratan sulfate proteoglycans (KSPGs) are degraded in lysosomes as part of normal homeostasis of glycoproteins."].
  The two reaction-level ids behind these rows, R-HSA-1793217 and
  R-HSA-2046239, have no cached entry, so nothing is quoted from them.

## 6. Proposed new rows

Four, on a gene that currently has no MF and no BP row at all. Term ids were
checked live in QuickGO for obsoletion; none appears in
`projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv`, the
only `target_terms.tsv` in `projects/`.

1. **GO:0061303 cornea development in camera-type eye, IMP, PMID:10802664.**
   The human loss-of-function genetics is the point of this gene. The
   comparator check was run term-first, and it returns positives (725
   exact-term rows across all taxa, 36 of them IMP), so the query can see
   annotation when it is there. Among those IMP rows is
   `Kera | 10090 | IMP | PMID:10802664 | MGI | acts_upstream_of_or_within`
   with `UniProtKB:O60938` in WITH/FROM: the mouse gene already carries this
   exact annotation, keyed to this human-only paper, with the human
   accession as the with/from. The experiment is human, so the row belongs on
   the human gene; filed as a WRONG_GENE_PRODUCT CHECK against MGI on the
   GO:0031012 row, with `record: MGI:MGI:1202398`.
2. **GO:0005201 extracellular matrix structural constituent, TAS,
   PMID:25701227.** Comparator-positive in the same role and the same family:
   human ACAN carries it by TAS (PMID:1569188), PRELP by TAS (PMID:7592739)
   and LUM by NAS (PMID:10892350). The broad parent is chosen over
   GO:0030021 extracellular matrix structural constituent conferring
   compression resistance, which six SLRPs carry by RCA/ISS from BHF-UCL,
   because compression resistance is the cartilage mechanism and nothing
   measures a swelling pressure contribution for corneal keratocan.
3. **GO:0030199 collagen fibril organization, ISS from UniProtKB:O35367,
   PMID:12665512.** The term's definition — "Any process that determines the
   size and arrangement of collagen fibrils within an extracellular matrix." —
   is what the mouse electron microscopy measured. Comparator-positive: human
   LUM carries it by NAS and human FMOD by IEA, and the phenotype is
   reproduced by X-ray scattering (PMID:14667839). The donor, mouse Kera, does
   not itself carry GO:0030199 or any is_a/part_of descendant of it — its
   whole GOA record is four rows (GO:0061303 IMP, GO:0005576 IBA, GO:0005576
   IEA, GO:0140150 TAS), checked in QuickGO. Under the settled convention the
   code stays ISS, which records a curator's inference from the donor's
   experimental data rather than a transfer of the donor's annotation; the
   donor's missing row is a curation gap, noted here and raised as a question.
4. **GO:0019958 C-X-C chemokine binding, ISS from UniProtKB:O35367,
   PMID:17911102.** The specific child is chosen over GO:0019956 chemokine
   binding because the ligand is identified. The donor does not carry
   GO:0019958, GO:0019956 or any chemokine-binding descendant (same four-row
   record), so the same ISS clause applies. None of the twelve proteoglycan
   accessions queried for molecular-function rows in QuickGO carries this term
   or any other chemokine-binding term (human ACAN, DCN, LUM, FMOD, OGN, PRELP,
   OMD and TSKU; mouse Kera, Lum, Fmod and Prelp), which is why this is flagged
   as the family's open question rather than as a convention being followed.

None of the four is an is_a/part_of ancestor or descendant of another, or of
any term already on the gene; both closures were fetched from QuickGO for each
pair. GO:0005201 is linked to GO:0031012 by `occurs_in`, which is outside the
relation set the redundancy rule uses, so the two can both stand.

## 7. Open questions and gaps

- No direct binding measurement exists between keratocan and any collagen.
  Every structural claim in the field, this review's included, runs through
  the knockout phenotype. Decorin's collagen-binding site is mapped to a
  specific LRR sequence; keratocan's is unknown. Genuine wet-lab gap.
- Whether the keratan sulfate chains or the core protein carry the
  fibril-spacing function has not been separated for keratocan, although the
  equivalent question for the CXCL1 interaction was settled (core protein).
- Mouse `Kera` has no GO annotation from its own knockout papers
  (PMID:12665512, PMID:14667839); its only experimental row is the IMP keyed
  to the human paper. A curation gap at MGI, not a knowledge gap.
- Whether GO should have a term for a matrix proteoglycan acting as a
  chemokine reservoir, as distinct from binding the chemokine.
- A paralogue observation, raised as a question and not filed as a defect
  because it is another gene's row: QuickGO shows exactly three annotations
  citing PMID:10802664 — the mouse Kera IMP, this gene's NAS extracellular
  matrix row, and human LUM with GO:0007601 visual perception by TAS from PINC.
  That paper cloned KERA and OGN, not lumican
  [source: PMID:10802664 "We cloned two additional SLRP genes highly expressed in cornea: KERA (encoding keratocan) in 12q and OGN (encoding osteoglycin) in 9q."],
  so the LUM row may be keyed to the wrong reference. Only the abstract is
  cached here and the paper does discuss corneal SLRPs generally, so this stays
  a query.
