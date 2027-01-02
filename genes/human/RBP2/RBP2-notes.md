# RBP2 (P50120) — review notes

Human RBP2 / CRBP-II / CRBPII, UniProtKB:P50120 (RET2_HUMAN), HGNC:9920, GeneID 5948,
chromosome 3. All database queries in these notes were run on 2026-12-31 unless stated.

## 0. Three different proteins are called "RBP2" — read every paper's subject first

This is the single most important thing about curating this entry, and it has already
corrupted both the provider record and the GOA rows.

1. **P50120 = cellular retinol-binding protein 2 (CRBP2, CRBPII)** — the subject of this
   review. A 134-residue, 15,707 Da soluble intracellular lipid-binding protein (iLBP) of
   the FABP family, read off its own SQ line
   (`SQ   SEQUENCE   134 AA;  15707 MW;`) in `RBP2-uniprot.txt`.
2. **RBBP2 / JARID1A / KDM5A**, UniProtKB:P29375 — a 1,690-residue, 192,095 Da nuclear
   H3K4me3/me2 demethylase, called "RBP2" (retinoblastoma-binding protein 2) throughout the
   chromatin literature. A different gene (HGNC KDM5A), different chromosome, no sequence
   relationship. The alias is real and is not disputed here: UniProt's own P29375 entry
   lists `RBP2` among KDM5A's gene-name synonyms, and `RBBP2` beside it (EBI dbfetch,
   2026-12-31). That is exactly why the collision propagates.
3. **RIM-BP2 / RIMBP2** — RIM-binding protein 2, a presynaptic active-zone scaffold,
   abbreviated "RBP2" in the synapse field.

A fourth, **RBP4**, is the secreted plasma retinol carrier, and is also distinct.

Within the iLBP family itself, **CRBP1 (RBP1, P09455)**, **CRBP3 (RBP5)** and the
**CRABPs (CRABP1, CRABP2)** bind overlapping ligands and are usually assayed beside
CRBP2; several GOA references on this entry turn out to be about those relatives rather
than about CRBP2. Every claim below is marked with the species and the protein actually
assayed.

## 1. What the human protein is and does

- UniProt's curated one-liner is `[source: file:human/RBP2/RBP2-uniprot.txt "FUNCTION: Intracellular transport of retinol."]`,
  with location `[source: file:human/RBP2/RBP2-uniprot.txt "SUBCELLULAR LOCATION: Cytoplasm."]`
  and fold `[source: file:human/RBP2/RBP2-uniprot.txt "Forms a beta-barrel structure that accommodates hydrophobic"]`
  ligands in its interior. Family: `[source: file:human/RBP2/RBP2-uniprot.txt "Belongs to the calycin superfamily. Fatty-acid binding"]`
  protein (FABP) family; PANTHER family PTHR11955.
- Tissue: `[source: file:human/RBP2/RBP2-uniprot.txt "TISSUE SPECIFICITY: Higher expression in adult small intestine and to a"]`
  much lesser extent in fetal kidney — sourced to PMID:11274389, whose Fig. 5B states
  `[source: PMID:11274389 "the CRBP II mRNA was confined to the small intestine in the adult, whereas among fetal tissues, it could be detected only in the kidney, albeit at very low levels"]`.
  Note that PMID:11274389 is itself a **CRBP III** paper (see section 5); the CRBP II data
  it carries are the comparison panel, so UniProt's citation is correct even though the
  paper's subject is a paralogue. Independently,
  `[source: PMID:32195347 "It is expressed solely in the absorptive epithelium of the adult small intestine, most abundantly in the jejunum, where it binds all-trans-retinol or retinaldehyde and accounts for 0.4 to 1.0% of total soluble protein"]`
  (introduction, citing earlier work). UniProt's own cross-references agree:
  `[source: file:human/RBP2/RBP2-uniprot.txt "HPA; ENSG00000114113; Tissue enriched (intestine)."]`
- Ligand sites: UniProt carries `BINDING 41` and `BINDING 109` for all-trans-retinol
  (`ChEBI:CHEBI:17336`), both with `ECO:0000269|PubMed:18076076`, the 1.2 Å human CRBP-II
  structure. PMID:18076076 is a brief communication with **no abstract** in PubMed, so the
  cached record has no quotable prose; the structural claim is used through the UniProt
  feature table instead. The entry lists 102 PDB structures (`grep -c '^DR   PDB;'` on its own flat file; 2RCQ and 2RCT are the
  Tarter structures; 6BTH and 6BTI are the 2-AG and AEA complexes of PMID:32195347); many
  of the rest are engineered hCRBPII fluorogen-binding variants, not wild-type biology.

### Residue numbering

Both modern ligand papers number residues on the mature protein (initiator Met removed),
i.e. **paper position n = UniProt position n+1**. PMID:32195347's binding-site residues
K40, T51, T53, Y60, E72, Q97 and Q108 are UniProt K41, T52, T54, Y61, E73, Q98 and Q109;
PMID:33631211's T51 and V62 are UniProt T52 and V63. UniProt's own BINDING features at 41
and 109 are the same two residues the 2020 paper calls K40 and Q108. Each mapping was
checked against the SQ line in `RBP2-uniprot.txt`.

## 2. Retinoid binding and the chaperone mechanism (the core function)

- `[source: PMID:21382444 "serve as intracellular retinoid chaperones that bind retinol and retinal with high affinity and facilitate substrate delivery to select enzymes that catalyze retinoic acid (RA) and retinyl ester biosynthesis"]`
  — this is the field's own statement of the mechanism, for CRBPI and CRBPII together.
- Affinities: `[source: PMID:21382444 "CRBPI and CRBPII, respectively, bind 9-cis-retinol (K'(d), 11nM and 68nM) and 9-cis-retinal (K'(d), 8nM and 5nM) with high affinity."]`
  and `[source: PMID:21382444 "No significant 9-cis-RA binding was observed with CRBPI or CRBPII."]`
  The **species of the recombinant proteins is not stated** in that paper (vectors
  pMONCRBP / pMONCRBPII; the paper notes the proteins are >95% / ~91% conserved across
  species), so no species is asserted here. That CRBP2 does **not** bind retinoic acid is
  the fact that separates it from the nuclear-receptor-loading members of the family
  (section 6).
- Reactome models the chaperone step explicitly, with the retinoid acted on **while bound
  to RBP2**: `[source: Reactome:R-HSA-975608 "This reaction in enterocytes generates atREs that can be packaged into chylomicrons for transport"]`
  (event name: LRAT esterifies RBP2:atROL and FACYLs to atREs), and
  `[source: Reactome:R-HSA-975629 "Although the enzyme catalysing retinal reduction in human enterocytes is not identified, the best candidate is retinol dehydrogenase 11 (RDH11, RalR1)."]`
  (event name: RDH11 reduces RBP2:atRAL to RBP2:atROL), with the AKR variant at
  `[source: Reactome:R-HSA-2855252 "RDH11 is the best-characterised enzyme that reduces all-trans-retinal (atRAL) to all-trans-retinol (atROL)."]`.
  The pathway context is `[source: Reactome:R-HSA-975634 "In enterocytes, retinoids bind to retinol-binding protein (RBP). Transport from enterocytes to the liver happens via chylomicrons"]`.
- The oldest and most direct evidence for the mechanism is in **rat**:
  `[source: PMID:3417642 "retinaldehyde bound to CRBP(II) was found to be available for reduction by microsomal preparations from rat small intestinal mucosa"]`,
  and `[source: PMID:3417642 "The product retinol remained complexed to CRBP(II)."]`.
  Binding also sets the direction:
  `[source: PMID:3417642 "Retinol bound to CRBP(II) could not be oxidized by the microsomal activity in the presence of NAD+, while free retinol or retinol bound to bovine serum albumin was oxidized to retinaldehyde."]`
  The same paper is honest about what presentation does not do:
  `[source: PMID:3417642 "The microsomal enzyme activity reduced free and bound retinaldehyde to approximately the same extent"]`,
  so the protein's measured contribution there is to block the reverse reaction, not to
  accelerate the forward one. That is why the chaperone term is used and a protein-protein
  interface is left as an open question.
- The enzyme co-distribution evidence is older and is in an unstated species (Ong
  laboratory, intestinal mucosa): `[source: PMID:8228637 "we found nearly identical gradients of CRBP(II), retinal reductase, and LRAT levels down the duodenal-ileal axis, suggesting coordinate regulation of these three proteins"]`.
- In vivo (mouse): `[source: PMID:12138113 "The saturable component of intestinal retinol uptake is impaired in CRBP II(-/-) mice."]`
  and `[source: PMID:12138113 "The knockout mice, while maintained on a vitamin A-enriched diet, have reduced (40%) hepatic vitamin A stores but grow and reproduce normally."]`
  Abstract-only in the cache (`full_text_available: false`).

**Conclusion on the molecular function.** The claim that survives is not "molecular
carrier activity" in the abstract but the specific bind-and-present activity that GO now
has a term for, `GO:7770043` lipid chaperone activity, whose definition is "Binding to a
lipid and delivering it to an acceptor protein, including enzymes, nuclear receptors, and
other lipid-binding proteins. The lipid may be presented while bound to the chaperone for
enzymatic modification or signaling, or fully transferred to the acceptor protein"
(QuickGO, 2026-12-31). The repository already uses it as the core MF for GM2A, another
soluble lipid-presenting protein (`genes/human/GM2A/GM2A-ai-review.yaml`). Both
`GO:0140104` rows on this entry are therefore MODIFYed to it; `GO:7770043` is an
is_a descendant of `GO:0140104` through `GO:0005319` lipid carrier activity (QuickGO
ancestors: GO:0003674, GO:0005319, GO:0140104, GO:7770043), so this is a refinement, not a
lateral move.

## 3. The second ligand class: monoacylglycerols, including 2-AG

This is the most important biology discovered since the entry was written, and GO has no
term for it.

- `[source: PMID:32195347 "The apparent binding constant (Kd) for 2-AG binding to RBP2, based on changes in protein fluorescence, was 27.1 ± 2.4 nM."]`
  These titrations used mouse protein: `[source: PMID:32195347 "recombinant mouse RBP2 was purified. Incubation of holo-RBP2 with 2-AG, 2-OG, 1-AG, or 2-LG displaced retinol from its RBP2 binding pocket"]`.
- The **human** protein evidence in the same paper is structural:
  `[source: PMID:32195347 "human RBP2 was cocrystallized with 2-AG [PDB (Protein Data Bank) 6BTH] or AEA (PDB 6BTI), and the structures were solved at 1.35 and 1.45 Å, respectively"]`
  and `[source: PMID:32195347 "The endocannabinoids bind to the same site as retinol, and their spatial orientations resemble those observed for the retinoid moiety"]`.
- The systematic screen was run on the **human** protein:
  `[source: PMID:33631211 "the HTS performed on human recombinant CRBP2 revealed nine independent hits"]`,
  clustering into 1-monoacylglycerols, 2-monoacylglycerols, N-acylethanolamides and fatty
  acids; `[source: PMID:33631211 "CRBP2 reveals binding selectivity toward polyunsaturated MAGs with the highest prevalence for 2-AG endocannabinoid"]`.
  The specificity determinants are `[source: PMID:33631211 "we identify T51 and V62 as key amino acids that enable the broadening of ligand selectivity to MAGs in CRBP2 as compared with retinoid-specific CRBP1"]`
  (UniProt T52 and V63).
- In vivo consequence (mouse): `[source: PMID:32195347 "Levels of 2-AG were significantly higher, by approximately 50%, in mucosal scrapings from Rbp2−/− mice"]`
  and `[source: PMID:32195347 "Plasma levels of GIP for the Rbp2−/− mice were elevated by approximately twofold compared to the matched WT mice"]`.
- Follow-up (mouse): `[source: PMID:35552670 "Single cell transcriptomic and immunohistochemical studies establish that RBP2 is highly expressed in enteroendocrine cells (EECs) that produce incretins, either GIP or glucagon-like peptide-1."]`
  and `[source: PMID:35552670 "Total and GIP-positive EECs are significantly lower in Rbp2-/- mice."]`

**Ontology gap.** GO has `GO:0019992` diacylglycerol binding but no monoacylglycerol or
acylglycerol binding MF term (QuickGO term search for "monoacylglycerol", "acylglycerol
binding" and "glyceride binding", 2026-12-31, returned only metabolic-process,
kinase, lipase and acyltransferase terms). A `proposed_new_terms` entry requests
"monoacylglycerol binding" under `GO:0008289`; the core function carrying it uses
`proposed_molecular_function` rather than an ill-fitting id. No `NEW` annotation row is
created, because there is no term to put in one.

This gap is also why the `GO:0008289` lipid binding row is **accepted** and not called
too general, even though two of its descendants (`GO:0005504` and `GO:0005501`) are
asserted on the entry. Those two descendants cover the fatty acid and the retinoid ligands;
neither covers the monoacylglycerols, so lipid binding is the only row on the entry that
expresses the third ligand class, and for that class it is as precise as GO currently
allows. The same shape of argument keeps `GO:0005501` retinoid binding above its
alcohol-specific descendants. If `monoacylglycerol binding` is created, the lipid binding
row becomes genuinely redundant and should be revisited; that is said in the row's reason.

## 4. Fatty acid binding is real but secondary; fatty acid transport is not shown

`[source: PMID:33631211 "Dramatic change in the affinity was observed for nonesterified docosatetraenoic acid, for which the Kd was eight times higher than for 2-AG."]`
— so human CRBP2 does bind a free fatty acid (C22:4), about eight-fold more weakly than
its best ligand, in the human-protein screen. That is positive, direct, human support for
`GO:0005504` fatty acid binding, which GOA carries only as an IBA. It is kept, as non-core:
the pocket that accommodates a polyunsaturated acyl chain on a glycerol backbone also
accommodates the free acid, and no fatty-acid-dependent function of CRBP2 has been shown.

The same datum does **not** support `GO:0015908` fatty acid transport, which is a separate
claim about the protein doing part of the work of moving fatty acids: no transport,
flux, or loss-of-function fatty-acid phenotype has been reported for any CRBP2. The
distinction between the two rows is exactly binding versus transport, and it is stated in
both reasons.

## 5. GOA reference problems on this entry

The entry carries 23 GOA rows (counted from `RBP2-goa.tsv`: 4 IBA, 8 IEA, 11 TAS; by
reference, 4 GO_REF:0000033, 1 GO_REF:0000044, 6 GO_REF:0000107, 1 GO_REF:0000120, 8
Reactome and 3 PMID-based TAS from PINC). Seven of the 23 are `GO:0005829` cytosol.

### 5a. PMID:1654334 is a CRABP paper, not a CRBP paper (GO:0008544 epidermis development)

`[source: PMID:1654334 "Cellular retinoic acid binding proteins (CRABP) are low molecular weight proteins whose precise function remains unknown."]`
and `[source: PMID:1654334 "we have cloned the human CRABP-II cDNA as well as the coding region of human CRABP-I"]`.
The paper is about CRABP-I and CRABP-II (retinoic acid-binding proteins, genes CRABP1 and
CRABP2) in human skin; it studies neither CRBP-I nor CRBP-II. The epidermis-development
claim belongs to CRABP2 (P29373), whose retinoic-acid-induced expression in skin is the
paper's actual result. The abbreviation CRABP-II versus CRBP-II is the collision. RBP2
itself is intestine-restricted. Row removed; `WRONG_REFERENCE` / `SYMBOL_COLLISION`
defect filed against PINC with `DELETE_ROW`.

### 5b. PMID:2992469 is a CRBP-I paper (GO:0006776 vitamin A metabolic process)

`[source: PMID:2992469 "We have isolated and sequenced a cDNA clone corresponding to the human cellular retinol-binding protein (CRBP)."]`
In 1985 "cellular retinol-binding protein (CRBP)" unqualified means type I (gene RBP1);
human CRBP-II was not cloned until the work behind U13831/PMID:7657783 a decade later. The
cited sequence is 134 residues, which is also the length of P50120, so the length alone
does not settle it; the naming convention and the date do. The **term** is nonetheless
correct for CRBP2 and is supported by other evidence on this entry, so the row is kept and
only the reference is queried (`WRONG_REFERENCE`, `PROBABLE`, `CHECK`, candidate
replacement PMID:12138113). Full text was not read, so the claim is a query and not a
correction.

### 5c. PMID:7657783 is on the right gene (GO:0005501 retinoid binding)

The cached abstract reports only CRBP type I and CRABP type II results, but UniProt cites
this paper as the source of the human RBP2 mRNA (EMBL U13831, AAC50162), so the full text
does cover CRBP-II. The cache is abstract-only, so the author statement a TAS needs could
not be read; no defect is filed and the row is judged on the biology. PINC's 2003-dated
TAS rows generally restate protein names rather than results.

### 5d. mouse Rbp2's own TAS rows citing PMID:11022035 are defensible

Mouse Q08652 carries `GO:0001523` and `GO:0005501` as TAS from PMID:11022035, a paper that
identifies **CRBP-III**. That looks like another paralogue slip, but the paper's own
opening sentence makes an author statement about CRBP-II:
`[source: PMID:11022035 "Cellular retinol-binding protein, type I (CRBP-I) and type II (CRBP-II) are the only members of the fatty acid-binding protein (FABP) family that process intracellular retinol."]`
A TAS needs exactly such a statement, so no defect is filed. Recorded here so the lead is
not re-opened.

## 6. The RIM-binding protein 2 collision: two human rows removed

This is the largest defect found. **PMID:31848688** is titled "RBP2 stabilizes slow Cav1.3
Ca2+ channel inactivation properties of cochlear inner hair cells" and its "RBP2" is
RIM-binding protein 2:
`[source: PMID:31848688 "Here we studied if the complex formation of Cav1.3 LTCCs with the presynaptic active zone proteins RIM2α and RIM-binding protein 2 (RBP2) can stabilize slow VDI."]`
and `[source: PMID:31848688 "We detected both RIM2α and RBP isoforms in adult mouse IHCs, where they co-localized with Cav1.3 and synaptic ribbons."]`

MGI curated that paper onto the right gene **and** onto the wrong one (QuickGO,
2026-12-31):

| gene product | term | code | reference | assigned_by |
|---|---|---|---|---|
| UniProtKB:Q80U40 mouse **Rimbp2** | GO:0098681 synaptic ribbon | IDA | PMID:31848688 | MGI |
| UniProtKB:Q99246 mouse **Cacna1d** | GO:0098681 synaptic ribbon | IDA | PMID:31848688 | MGI |
| UniProtKB:Q08652 mouse **Rbp2** (CRBP2) | GO:0098681 synaptic ribbon | IDA | PMID:31848688 | MGI |
| UniProtKB:P06768 rat **Rbp2** (CRBP2) | GO:0044325 transmembrane transporter binding | IPI (with UniProtKB:P97445) | PMID:31848688 | MGI |
| UniProtKB:Q08652 mouse **Rbp2** (CRBP2) | GO:0044325 transmembrane transporter binding | ISO (from UniProtKB:P06768) | PMID:31848688 | MGI |

The identical synaptic-ribbon row already sits on the correct gene, mouse Rimbp2, which is
what makes this a confirmed rather than a suspected wrong-gene call. P97445, the IPI
partner on the rat row, is mouse Cacna1a (Voltage-dependent P/Q-type calcium channel
subunit alpha-1A; resolved through EBI dbfetch) — a calcium channel, consistent with
RIM-BP2 and not with a cytosolic retinoid chaperone.

Ensembl Compara has since projected both rows onto human P50120 (GO_REF:0000107), and onto
CRBP2 orthologues across the vertebrates. Counting every page of the QuickGO result for
`GO:0098681` (queried with explicit `goUsage=exact`, **not** descendant-inclusive; 164
annotations across 39 distinct symbols, all 164 rows retrieved by pagination, 2026-12-31).
`GO:0098681` is a leaf, so the descendant-inclusive query returns the same 164 rows; the
parameter is named here because QuickGO's annotation search defaults to
`goUsage=descendants`, not to the exact term:

- 71 rows are on RBP2 / Rbp2 / CRBP2, in 71 distinct taxa — 1 IDA (mouse Q08652), 1 ISO
  (rat, RGD) and 69 IEA Ensembl projections, human P50120 among them;
- 58 rows are on CACNA1D / Cacna1d (52 + 6), the genuine Cav1.3 channel;
- only **2** rows are on Rimbp2 (the mouse IDA and a rat ISO), the gene the paper is about;
- the remaining 33 rows carry a bare accession as symbol (71 + 58 + 2 + 33 = 164).

So the mis-attributed cohort (71 rows) is far larger than the correctly attributed one
(2 rows). Fixing the mouse seed should withdraw the Ensembl projections that descend from
it, human P50120's among them, which is why the defect is filed against the donor record
(`MGI:MGI:97877` / `UniProtKB:Q08652`) rather than against Ensembl.

CRBP2 is expressed solely in small-intestinal absorptive epithelium and enteroendocrine
cells (section 1), has no transmembrane segment, and has never been reported in the
cochlea, in a hair cell, or at any synapse.

## 7. Localisation

- **Cytosol (`GO:0005829`), 7 rows, all kept.** A soluble 15.7 kDa protein with no signal
  peptide, no transmembrane segment and no targeting sequence, making up 0.4-1.0% of
  jejunal soluble protein (section 1); UniProt says Cytoplasm; Reactome places every
  RBP2-containing species in the cytosol; mouse Rbp2 is itself one of the seeds behind the
  cytosol IBA (MGI:MGI:97877) and carries a cytosol IDA of its own (PMID:25992653,
  enterocyte lipid-droplet proteome, MGI).
- **Cytoplasm (`GO:0005737`), 1 IEA row from the UniProt subcellular-location mapping
  (`UniProtKB-SubCell:SL-0086`).** `projects/CYTOPLASM.md` rule 2: the review asserts
  `located_in` cytosol (five Reactome TAS rows), which entails `located_in` cytoplasm, and
  QuickGO puts `GO:0005829` under `GO:0005737`, so the row is `TOO_GENERAL`. It is not
  `MODIFY`, because a propagated row cannot support a deeper term (rule 3), and not
  `REMOVE`, because the claim is true (rule 6).
- **Nucleus (`GO:0005634`), 1 IBA row — over-annotated.** See section 8.
- No nuclear localisation of CRBP2 was found. A Europe PMC search for ("CRBP-II" OR
  "CRBPII" OR "cellular retinol-binding protein II") AND (nucleus OR nuclear) returned 373
  records; the fifteen highest-ranked were inspected and are reviews, studies of the
  paralogues (CRBP-III, RBP7) and engineered-fluorophore papers, with none reporting a
  nuclear pool of CRBP2. The remaining records were not read, so this is an unsuccessful
  search rather than a demonstration of absence, and the nucleus verdict rests on the ligand
  argument instead.

## 8. The four IBA rows and the PAINT node

All four IBA rows come from one node, **PANTHER:PTN002278936**, which
`interpro/panther/PTHR11955/PTHR11955-paint.tsv` places at `taxon:6072` (Eumetazoa) — the
family root. `just phylo` could not be run (data.pantherdb.org is blocked in this
environment), so `RBP2-phylo.yaml` does not exist and no tree extract is quoted; the
`missing_tree_evidence` warnings on the two overruled IBA rows are expected.

What could be checked without the network: the PAINT extract's seed lists against the GOA
`WITH/FROM` column, **item by item**, and the extract's date against the row's DATE
column. For all four rows the two lists are identical once the `PANTHER:PTN002278936`
self-reference (present in GOA, absent from the extract) is set aside, and the dates agree
exactly — GO:0005634 and GO:0005829 both 20251218, GO:0005504 and GO:0015908 both
20250903. Nothing was added or dropped, and the extract does not post-date these rows. The
comparison was made set against set with a parser rather than by eye (14, 8, 9 and 8 seeds
respectively for GO:0005504, GO:0005634, GO:0005829 and GO:0015908, with the symmetric
difference empty in every case), and the node's taxon in the extract is `taxon:6072` on all
four lines.

Seed identities (MGI via NCBI eutils with the full `MGI:MGI:nnnnn` cross-reference and the
returned record's own MGI xref verified; RGD via EBI dbfetch `uniprotxml` cross-references,
since rest.rgd.mcw.edu is blocked; WB via NCBI eutils):

| seed | gene | organism |
|---|---|---|
| MGI:MGI:101790 | Fabp5 | mouse |
| MGI:MGI:88038 | Fabp4 | mouse |
| MGI:MGI:88491 | Crabp2 | mouse |
| MGI:MGI:95476 | Fabp3 | mouse |
| MGI:MGI:95479 | Fabp1 | mouse |
| MGI:MGI:97877 | Rbp2 (CRBP2, the orthologue of this gene) | mouse |
| RGD:2590 (P02692) | Fabp1 | rat |
| RGD:2591 (P02693) | Fabp2 | rat |
| RGD:2592 (P80020) | Fabp6 / gastrotropin | rat |
| RGD:69048 (P07483) | Fabp3 | rat |
| RGD:70997 (P55053) | Fabp5 | rat |
| UniProtKB:O15540 | FABP7 | human |
| UniProtKB:P02689 | PMP2 (myelin P2) | human |
| UniProtKB:P05413 | FABP3 | human |
| UniProtKB:P07148 | FABP1 | human |
| UniProtKB:P09455 | RBP1 (CRBP1) | human |
| UniProtKB:P12104 | FABP2 | human |
| UniProtKB:P29373 | CRABP2 | human |
| UniProtKB:P40220 | CRABP1 | chicken |
| UniProtKB:Q01469 | FABP5 | human |
| UniProtKB:Q09139 | FABP7 | bovine |
| WB:WBGene00002257 | lbp-5 | C. elegans |
| WB:WBGene00002260 | lbp-8 | C. elegans |

Note that the comparator and seed set spans five organisms (mouse, rat, human, chicken,
bovine) plus C. elegans, so a taxon-restricted query over human and mouse alone would miss
the rat and chicken seeds; the per-seed lookups above were run per organism.

- **`GO:0005829` cytosol (IBA): accepted.** The orthologue itself (MGI:MGI:97877) is among
  the seeds, which the IBA policy in CLAUDE.md says is correct and expected, not circular.
- **`GO:0005504` fatty acid binding (IBA): kept as non-core**, on the gene's own human
  evidence (section 4), not on the node.
- **`GO:0005634` nucleus (IBA): over-annotated for this branch.** Every seed carrying the
  nuclear claim is an iLBP that loads a *nuclear-receptor* ligand: Fabp4 and Fabp5
  (PPAR ligands), Crabp2/CRABP2 and CRABP1 (retinoic acid to RARs), Fabp1, and C. elegans
  lbp-8. CRBP2's ligands are retinol, retinaldehyde and monoacylglycerols, and it does not
  bind retinoic acid at all
  (`[source: PMID:21382444 "No significant 9-cis-RA binding was observed with CRBPI or CRBPII."]`),
  so the mechanism the node encodes has no substrate in this branch. Against the verdict:
  the node is the family root, so CRBP2 is inside the clade the seeds span by construction,
  and mouse Rbp2 is a seed on the sibling cytosol row. That is answered in the row's reason
  rather than ignored. Downgraded rather than removed, because the node is sound for most
  of the family and the tree could not be inspected.
- **`GO:0015908` fatty acid transport (IBA): over-annotated**, for the participation
  reason in section 4.

## 9. The Affinage record is about the wrong protein

`RBP2-deep-research-affinage.md` (fetched 2026-06-10 from
`https://affinage.wi.mit.edu/api/gene/RBP2`, `uniprot_accession: P50120`) opens
`[source: file:human/RBP2/RBP2-deep-research-affinage.md "RBP2 (KDM5A/JARID1A) is a nuclear histone demethylase that erases the active chromatin marks H3K4me3 and H3K4me2 through its JmjC catalytic domain"]`
and treats CRBP2 as a moonlighting sideline of that protein:
`[source: file:human/RBP2/RBP2-deep-research-affinage.md "Strikingly, the same gene product, designated CRBP2, functions in intestinal enterocytes as a cytosolic retinoid-binding protein"]`.
They are not the same gene product. The record's "Affinage mechanism profile" is grounded
accordingly on KDM5A: `GO:0140096`, `GO:0016491`, `GO:0003677`, `GO:0140110`,
`GO:0005634`, `GO:0005694`, partners RB1, RBL2, MAD1, PIAS4, EZH2, HDAC1, NRIP1, and
complexes PRC2 and the MRG15 complex — none of which belongs to P50120. The record's own
1993 finding describes its subject as a "~195 kDa nuclear phosphoprotein", which matches
KDM5A's 192,095 Da and cannot be a 15,707 Da iLBP.

Of the 30 dated findings, 26 are KDM5A/RBBP2 — the chromatin, pRB, PRC2, ARID-domain,
tumour and EMT entries, including the 1993 pRB-binding-protein paper PMID:8414517 whose
"~195 kDa nuclear phosphoprotein" is plainly not a 15.7 kDa iLBP. Only **4** of the 30 are
about this protein: PMID:8228637 (intestinal CRBP(II)/enzyme gradients),
PMID:21382444 (9-cis-retinoid affinities), PMID:32195347 (2-AG and MAG binding) and
PMID:33631211 (MAG selectivity, T51/V62). Those four are reported accurately — for example
`[source: file:human/RBP2/RBP2-deep-research-affinage.md "CRBP2 binds 9-cis-retinol (Kd ~68 nM) and 9-cis-retinal (Kd ~5 nM) with high affinity, but does not significantly bind 9-cis-retinoic acid, as measured by fluorescence spectroscopy."]`
matches PMID:21382444's abstract. But nothing in the record carries a claim about CRBP2
that its primary sources do not carry better, so **the review cites the Affinage file only
where it is itself the evidence, namely for the conflation defect**, and not beside any
paper it merely restates. A `WRONG_GENE_PRODUCT` defect with `resource: AFFINAGE` is filed
against the record.

## 10. Curation gaps (not knowledge gaps) and open questions

- Mouse Rbp2 carries `GO:0140767` enzyme-substrate adaptor activity (ISO from rat
  RGD:3544, on the strength of PMID:3417642, whose title is "Reduction of retinaldehyde
  bound to cellular retinol-binding protein (type II) by microsomes from rat small
  intestine"); human P50120 does not. No
  `NEW` row is proposed: the term sits under `GO:0030674` protein-macromolecule adaptor
  activity, which asserts binding to the acceptor **protein**, and no CRBP2-enzyme complex
  has been demonstrated. `GO:7770043` lipid chaperone activity expresses the demonstrated
  claim without that commitment. Recorded as a question instead.
- `GO:0034633` retinol transport is **not** proposed, and the comparator check is the
  reason. Restricted to human, mouse and rat, the term had 77 annotations when queried with
  explicit `goUsage=exact` on 2026-12-31, every page retrieved by pagination, across 14
  distinct symbols:

  | symbols | rows |
  |---|---:|
  | RBP4, Rbp4 (the plasma carrier; human P02753 carries it by IC and IBA) | 32 |
  | STRA6, Stra6, Stra6l (the membrane receptor; mouse O70491 by IMP and IGI) | 36 |
  | ABCA4 | 1 |
  | eight bare accessions (B3KPB8, B3KR81, B3KRT6, B4E0R8, B7Z5G7, B7Z5G8, B7Z7C7, KIAA1529) | 8 |

  32 + 36 + 1 + 8 = 77. The same three taxa return **139** rows descendant-inclusive, over the
  same 14 symbols, because QuickGO's annotation search defaults to `goUsage=descendants` rather
  than to the exact term and folds in 62 rows of `GO:0034632` retinol transmembrane transporter
  activity, a molecular function term. Every figure in this bullet is the exact-term figure and
  the parameter was passed explicitly; the descendant-inclusive total is given only for
  comparison, and the absence below is the same under either query. Not one row sits on RBP1, RBP2, RBP5 or RBP7 in any of the three
  species: human RBP1 (P09455) has 32 annotations and none is this term, and the full
  annotation lists of mouse Q08652 (21 rows) and rat P06768 (16 rows) were retrieved and do
  not contain it. The query returns positives, so the absence is not a malformed-query
  artefact. Read as a convention that reserves the transport term for the plasma carrier that
  crosses a compartment boundary and the receptor that moves retinol across a membrane, and
  expresses the intracellular chaperone role as a molecular function instead. Raised as a
  question for GO rather than asserted.
- `GO:0016918` retinal binding is supported (CRBP2 binds all-trans-retinaldehyde and
  9-cis-retinal; Reactome models RBP2:atRAL) but cannot be added: CLAUDE.md flatly rejects a
  `NEW` term that is an is_a/part_of descendant of a term the gene already carries, and
  QuickGO lists `GO:0005501` retinoid binding — which is on this entry — among
  `GO:0016918`'s ancestors. Raised as a question. This is also the reason `GO:0005501` is
  accepted rather than called too general: at retinoid granularity it is the only row on the
  entry that covers the aldehyde ligand, since the asserted descendants (`GO:0019841`,
  `GO:1904768`) are both retinol-specific. (`GO:0008289` lipid binding, kept above it, covers
  the aldehyde only as a lipid, and is kept for the monoacylglycerol reason in section 3.)
- Whether the 2-AG that accumulates in Rbp2-/- mucosa acts on enteroendocrine cells through
  CB1/CB2 or through another receptor, and whether human CRBP2 variants affect incretin
  release, are genuine biological unknowns and are recorded as `knowledge_gaps`.

## 11. Tool and network notes

- `reactome.org`, `data.pantherdb.org`, `rest.uniprot.org`, `current.geneontology.org` and
  `rest.rgd.mcw.edu` are blocked here. Reactome events were read from the local cache;
  `R-HSA-2399913` and `R-HSA-975633` have no cached file and nothing is quoted from them.
- QuickGO (ancestors with `relations=is_a,part_of`), NCBI eutils, EBI dbfetch and the EBI
  proteins API were reachable and were used for every identifier in these notes. OLS was
  not used for ancestry.
- **QuickGO's annotation search defaults to `goUsage=descendants`, not to the exact term.** A
  `.../annotation/search?goId=...` call with no `goUsage` parameter returns the term *and* its
  descendants, so any count taken from such a call is descendant-inclusive and must not be
  described as an exact-term count. Every annotation count in these notes was re-run on
  2026-12-31 with `goUsage=exact` and with `goUsage=descendants` and is reported with the
  parameter named. For a leaf term the two agree, which is why the `GO:0098681` figures are
  unchanged; for `GO:0034633`, which has the molecular function child `GO:0034632`, they
  differ (77 exact against 139 descendant-inclusive in human, mouse and rat).
- `cache/go/terms.csv` was not used to judge obsoletion; every GO id authored here was
  checked live in QuickGO on 2026-12-31 and none is obsolete.
