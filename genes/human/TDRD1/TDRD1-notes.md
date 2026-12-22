# TDRD1 (human, UniProtKB:Q9BXT4) — research notes

Reviewer notes for the GO annotation review. Scope: human TDRD1 (Tudor domain-containing
protein 1; Cancer/testis antigen 41.1, CT41.1). HGNC:11712, chromosome 10, MANE-Select
ENST00000695399.1. 1180 aa, 132024 Da, four alternatively spliced isoforms
(`SQ   SEQUENCE   1180 AA;  132024 MW;` in `TDRD1-uniprot.txt`; I checked this against the SQ
line rather than copying a figure from a paper).

## 1. What the protein is

Domain architecture read off the UniProt feature table: an N-terminal disordered region
(1-66, 79-138), a MYND-type zinc finger at 170-206 that binds two Zn(2+) ions, and four
PROSITE-called Tudor domains at 312-372, 541-600, 762-821 and 990-1048. Pfam counts four
TUDOR repeats (PF00567) and one zf-MYND (PF01753); InterPro adds the staphylococcal-nuclease
OB-fold superfamily (IPR035437) that makes each Tudor an *extended* Tudor domain. PANTHER
places it in PTHR22948 (Tudor domain-containing), subfamily PTHR22948:SF4.

One PDB entry exists for the human protein: `DR   PDB; 5M9N; X-ray; 1.95 A; A/B=460-679.`
PDBe gives its title as "Crystal structure of human TDRD1 extended Tudor domain in complex
with a symmetrically dimethylated E2F peptide" (released 2016-11-16; the PDBe publication
record says "To be published", so there is no paper to cite). This is the only *human*
structural evidence that TDRD1's extended Tudor domain reads a symmetrically dimethylated
arginine (sDMA), and it is unpublished.

UniProt records human tissue restriction with experimental evidence:
`TISSUE SPECIFICITY: Testis and ovary specific. Also expressed in several cancers.
{ECO:0000269|PubMed:12704671}`. HPA calls the gene "Tissue enriched (testis)". Everything
else in the UniProt FUNCTION, SUBUNIT, SUBCELLULAR LOCATION and DOMAIN blocks carries
`{ECO:0000250}` — transferred from mouse, not measured in human.

## 2. Key papers

All quotes below are verbatim from the cached `publications/PMID_*.md` entries. **Every one
of these papers is cached abstract-only** (`full_text_available: false`) except PMID:23555854;
I grepped the `full_text_available:` field for each rather than assuming.

### Mouse loss-of-function — the backbone of the annotation set

- **PMID:17038506** (Chuma et al. 2006, PNAS; mouse). Targeted *Tdrd1/Mtr-1* mutation:
  "a targeted mutation in Tudor domain containing 1/mouse tudor repeat 1 (Tdrd1/Mtr-1), a
  tudor-related gene in mice, leads to male sterility because of postnatal spermatogenic
  defects". Localisation and epistasis: "TDRD1/MTR-1 predominantly localizes to
  nuage/germinal granules, an evolutionarily conserved structure in the germ line, and its
  intracellular localization is downstream of mouse vasa homologue/DEAD box polypeptide 4
  (Mvh/Ddx4)". Granule specificity: "Tdrd1/Mtr-1 mutants lack, and Mvh/Ddx4 mutants show,
  strong reduction of intermitochondrial cement, a form of nuage in both male and female germ
  cells, whereas chromatoid bodies, another specialized form of nuage in spermatogenic cells,
  are observed in Tdrd1/Mtr-1 mutants." And, importantly for the breadth of the germ-cell
  rows: "Hence, intermitochondrial cement is not a direct prerequisite for oocyte development
  and fertility in mice". So the knockout phenotype is **male**; female germ-cell development
  survives loss of the structure TDRD1 builds.

- **PMID:19465913** (Reuter et al. 2009, NSMB; mouse). This is the source of the mouse
  `piRNA processing` and `transposable element silencing by piRNA-mediated DNA methylation`
  IMP rows. "Complex formation is promoted by the recognition of symmetrically dimethylated
  arginines at the N terminus of Mili by the tudor domains of Tdrd1."; "Similar to a Mili
  mutant, mice lacking Tdrd1 show derepression of L1 transposons accompanied by a loss of DNA
  methylation at their regulatory elements and delocalization of Miwi2 from the nucleus to the
  cytoplasm."; "Mili piRNPs devoid of Tdrd1 accept the entry of abundant cellular transcripts
  into the piRNA pathway and accumulate piRNAs with a profile that is drastically different
  from that of the wild type."

- **PMID:39029469** (Gao et al. 2024, Dev Cell; mouse). The mechanism paper. "Here, we
  identify that Tudor domain-containing 1 (TDRD1) triggers IMC assembly via phase
  separation."; "TDRD1 phase separation is driven by the cooperation of its tetramerized
  coiled-coil domain and dimethylarginine-binding Tudor domains but is independent of its
  intrinsically disordered region."; "TDRD1 is recruited to mitochondria by MILI and
  sequentially enhances mitochondrial clustering and triggers IMC assembly via phase
  separation to promote piRNA processing."; "TDRD1 phase separation deficiency in mice
  disrupts IMC assembly and piRNA biogenesis, leading to transposon de-repression and
  spermatogenic arrest." Conservation statement matters for transferring to human:
  "Moreover, TDRD1 phase separation is conserved in vertebrates but not in invertebrates."

### Complex composition and granule residence (mouse)

- **PMID:17141210** (Hosokawa et al. 2007, Dev Biol; mouse). "In mice, nuage that is prominent
  in postnatal male germ cells is also called intermitochondrial cement or chromatoid
  bodies."; "TDRD1/MTR-1, which contains Tudor domain repeats, is a specific component of the
  mouse nuage"; "We show that TDRD6 and TDRD7/TRAP, which also contain multiple Tudor domains,
  specifically localize to nuage and form a ribonucleoprotein complex together with
  TDRD1/MTR-1." This paper is the source of the mouse `chromatoid body` (IDA),
  `ribonucleoprotein complex` (IDA, MGI) and one `cytoplasm` (IDA, MGI) row.

- **PMID:19735482** (Kojima et al. 2009, Genes Cells; mouse). "We found that both MILI and MIWI
  bind to TDRD1/MTR-1, which is also an essential protein for spermatogenesis."; "the
  subcellular localizations of MILI and TDRD1/MTR-1 were altered, and chromatoid body
  formation was impaired in the MIWI-null round spermatids".

### Tudor-domain specificity (mouse, zebrafish)

- **PMID:22996915** (Mathioudakis et al. 2012, RNA; **murine** TDRD1, stated in the abstract:
  "We measured the binding affinity of the four individual extended Tudor domains (TDs) of
  murine TDRD1 protein for three different methylarginine-containing peptides from murine Piwi
  protein MILI."). "The results show a preference of TD2 and TD3 for consecutive MILI peptides,
  whereas TD4 and TD1 have, respectively, lower and very weak affinity for any peptide."; "The
  crystal structure of TD3 bound to a methylated MILI peptide shows an unexpected orientation
  of the bound peptide, with additional contacts of nonmethylated residues being made outside
  of the aromatic cage"; "the results show that TDRD1 can accommodate different peptides from
  different proteins, and can therefore act as a scaffold protein for complex assembly in the
  piRNA pathway". UniProt's `CC DOMAIN` line restates this by similarity for the human entry.

- **PMID:21743441** (Huang et al. 2011, EMBO J; **zebrafish**). "We show that zebrafish Tdrd1
  is required for efficient Piwi-pathway activity and proper nuage formation."; "we find that
  Tdrd1 binds both zebrafish Piwi proteins, Ziwi and Zili, and reveals sequence specificity in
  the interaction between Tdrd1 tudor domains and symmetrically dimethylated arginines (sDMAs)
  in Zili"; "we show that Tdrd1 complexes contain piRNAs and RNA molecules that are longer than
  piRNAs". Note the last sentence is about what the **complex** contains, not about TDRD1
  binding RNA directly (see §5).

### Human data

- **PMID:37041411** (Kim et al. 2023, Oncogene; **human** prostate cancer cells). The only
  experimental paper on the human protein's interactions. "TDRD1, a germ cell-specific gene,
  is erroneously expressed in more than half of prostate tumors"; "In the cytoplasm, TDRD1
  interacts with methylated Sm proteins in a PRMT5-dependent manner. In the nucleus, TDRD1
  interacts with Coilin, the scaffold protein of Cajal bodies."; "Ablation of TDRD1 in prostate
  cancer cells disrupted the integrity of Cajal bodies, affected the snRNP biogenesis, and
  reduced cell proliferation." This is an **ectopic** context: TDRD1 is not normally expressed
  in prostate epithelium, so I did not propose a Cajal body (GO:0015030) or snRNP-assembly
  (GO:0000387) row from it (see §6). It does, however, independently show that the *human*
  protein is a methylarginine reader — the same chemistry as the mouse/zebrafish Piwi work,
  with Sm proteins as the sDMA-bearing partner.

- **PMID:12704671** (Loriot et al. 2003, Int J Cancer; human). The cancer/testis-antigen paper
  behind UniProt's tissue-specificity statement. Background only.

- **PMID:23319146 / PMID:23555854** (human prostate cancer; ERG drives TDRD1 transcription via
  promoter demethylation) and **PMID:35790000** (Wnt/TCF7L2 activates the TDRD1 promoter during
  spermatogonial stem cell formation). These are about regulation *of* TDRD1, not about what
  TDRD1 does, and give no GO-annotatable function. PMID:35790000's abstract never states the
  species of the SSC work; it speaks of "embryonic stem cells", "SSCs" and "improving animal
  productivity", so I do not call it human or mouse.

## 3. The mouse donor record, read at source (QuickGO, 2026-12-22)

Every ISS and IEA row on human TDRD1 names `UniProtKB:Q99MV1` (mouse Tdrd1) as its donor. I
queried that accession in QuickGO: **35 annotations** on the exact terms (not
descendant-expanded; I use the exact-term convention for every count in this file). The
experimental rows are:

| Term | Code | Reference | Assigned by |
|---|---|---|---|
| GO:0007281 germ cell development | IMP | PMID:17038506 | UniProt |
| GO:0007283 spermatogenesis | IMP | PMID:17038506, PMID:19465913 | UniProt |
| GO:0034587 piRNA processing | IMP | PMID:19465913 | UniProt |
| GO:0141196 TE silencing by piRNA-mediated DNA methylation | IMP | PMID:19465913 | UniProt |
| GO:0043186 P granule | IDA | PMID:17038506, PMID:19465913, PMID:20439430 | UniProt |
| GO:0071546 pi-body | IDA | PMID:19861488, PMID:20011505, PMID:20059948 | UniProt |
| GO:0033391 chromatoid body | IDA | PMID:17141210 | MGI |
| GO:1990904 ribonucleoprotein complex | IDA | PMID:17141210 | MGI |
| GO:0005737 cytoplasm | IDA/EXP | PMID:14550528, PMID:17141210, PMID:20439430 | MGI, UniProt |
| **GO:0045202 synapse** | **IDA + EXP** | **PMID:25211037** | **SynGO** |
| GO:0005829 cytosol | TAS | Reactome:R-MMU-5605205 and six sibling events | Reactome |

So each human ISS/IEA row except the synapse row sits on a real mouse experimental row. I
checked the **assigner** of each donor row rather than assuming MGI: the synapse row is
**SynGO**, not MGI, which matters because `just export-source-defects` routes by `resource`.

Mouse Q99MV1 does **not** carry `GO:0030719 P granule organization` experimentally (IBA only),
and carries no molecular-function term at all beyond bare `GO:0005515 protein binding` (five
IPI rows, donors Q8BVN9, PR:Q8K1H1, Q8CDG1 ×2, Q8VD46). I checked GO:0140034, GO:0140693,
GO:0015030 and GO:0000387 on Q99MV1 **including descendants**: zero hits for each. The two NEW
rows proposed in this review therefore transfer an inference from the mouse experimental data
rather than an annotation the donor carries; that missing mouse annotation is a **curation gap**
worth filing at MGI/UniProt, not a knowledge gap.

Human Q9BXT4 itself has exactly 21 annotations in QuickGO, matching `TDRD1-goa.tsv` row for
row. **There is not one molecular-function annotation on the human gene**, and not one
experimental row of any kind.

## 4. The synapse row — the clear defect in this gene's annotation set

`GO:0045202 synapse`, `is_active_in`, IEA, GO_REF:0000107, Ensembl Compara, WITH/FROM
`UniProtKB:Q99MV1|ensembl:ENSMUSP00000107233`.

Traced to source: the mouse row is SynGO's, from **PMID:25211037**, "In-depth protein profiling
of the postsynaptic density from mouse hippocampus using data-independent acquisition
proteomics". Its abstract: "Using ion-mobility enhanced data-independent label-free LC-MS/MS,
we established a reference proteome of crude synaptosomes, synaptic junctions, and PSD derived
from mouse hippocampus including TOP3-based absolute quantification values for identified
proteins."; "The final dataset across all fractions comprised 49 491 peptides corresponding to
4558 protein groups."

This is a 4558-protein reference dataset from crude subcellular fractions. Detection in such a
fraction is not evidence that a protein *acts* there, which is what `is_active_in` asserts. The
human projection is worse: UniProt's own experimentally-evidenced statement is that human TDRD1
is testis- and ovary-specific, and nothing places it in human brain. I did not read the paper's
supplementary tables (the cache is abstract-only), so the mouse row is filed as a `CHECK` query
against SynGO about the **qualifier**; the human row is filed for deletion against Ensembl,
which does not depend on the table, because a testis/ovary-restricted protein cannot be active
in a hippocampal postsynaptic density whatever the mouse proteome contains.

## 5. Evidence for and against each annotated claim

- **piRNA processing (GO:0034587)** — strongly supported. Mouse IMP (PMID:19465913) shows the
  piRNA population is grossly altered without Tdrd1; the 2024 mechanism paper ties it to IMC
  assembly. Core.
- **Transposon silencing by piRNA-directed DNA methylation (GO:0141196)** — strongly supported
  (mouse IMP, L1 derepression with loss of DNA methylation at regulatory elements). Not an
  ancestor or descendant of GO:0034587 (checked in QuickGO): the two are separate claims. Core.
- **Spermatogenesis (GO:0007283)** — mouse IMP ×2; male sterility. Core. Checked: GO:0007283 is
  **not** a descendant of GO:0007281 germ cell development (its parents run through
  GO:0048232 male gamete generation), so accepting both is not parent/child redundancy.
- **Germ cell development (GO:0007281)** — true (mouse IMP) but a broad wrapper. I deliberately
  did **not** call it TOO_GENERAL even though GO:0030719, which is asserted on the gene, is a
  descendant of it: GO's only path from GO:0030719 up to GO:0007281 runs
  GO:0030719 → GO:0007315 germ plasm assembly → GO:0007314 oocyte anterior/posterior axis
  specification → GO:0007309 → GO:0007308 oocyte construction → oocyte development →
  GO:0007281 (checked in OLS and QuickGO). The mouse knockout explicitly rules the oocyte half
  out, so leaning on that path would be unsound. Kept non-core.
- **P granule organization (GO:0030719)** — the claim (TDRD1 builds a germ granule) is the best
  supported thing about the protein: mouse mutants lack intermitochondrial cement, zebrafish
  mutants have improper nuage, and the 2024 paper gives the phase-separation mechanism. The
  *term*, however, is placed under germ plasm assembly and thence under oocyte A/P axis
  specification; see §7. Accepted, with the ontology problem recorded separately.
- **P granule (GO:0043186) / pi-body (GO:0071546)** — pi-body is defined as "A P granule that
  contains the PIWIL2-TDRD1 module ... The pi-body corresponds to the cementing material
  between mitochondria found in gonocytes", and QuickGO confirms GO:0043186 is among its
  ancestors. So the two `located_in` P granule rows are entailed by the two `located_in`
  pi-body rows and are TOO_GENERAL. The third P granule row carries `is_active_in`, a stronger
  qualifier that no pi-body row asserts, so it is kept rather than collapsed — the same
  reasoning the cytoplasm policy applies to `located_in cytosol` vs `is_active_in cytoplasm`.
- **Chromatoid body (GO:0033391)** — mouse IDA (PMID:17141210). I checked the ancestry rather
  than assuming: GO:0033391 is **not** a descendant of GO:0043186 P granule; they are siblings
  under GO:0035770 ribonucleoprotein granule / GO:0043228. So it is a second, distinct granule,
  and it is not redundant with the P granule rows. Non-core, because chromatoid bodies survive
  in Tdrd1-null mice.
- **Cytoplasm (GO:0005737)** — eukaryotic cytoplasm policy; two propagated `located_in` rows,
  both entailed by `located_in` pi-body and chromatoid body. TOO_GENERAL, never MODIFY
  (propagated rows stop at cytoplasm by construction).
- **Ribonucleoprotein complex (GO:1990904)** — true (mouse IDA, the TDRD1/TDRD6/TDRD7 nuage
  RNP). No more specific complex term is asserted on the gene and GO:0033391 is not a descendant
  of it, so this is KEEP_AS_NON_CORE rather than TOO_GENERAL.
- **Synapse (GO:0045202)** — see §4. Removed.

## 6. What I did **not** propose, and why

- **GO:0015030 Cajal body** and **GO:0000387 spliceosomal snRNP assembly**, from PMID:37041411.
  The data are human and experimental, but they come from prostate tumour cells in which the
  gene is, in the paper's own words, "erroneously expressed". The abstract reports an
  interaction with Coilin, not a localisation of TDRD1 to Cajal bodies, and the snRNP effect is
  a consequence of losing Cajal-body integrity rather than a step TDRD1 performs. Raised as a
  question instead. (UniProt's CD-CODE cross-references list both "IMC (intermitochondrial
  cement)" and "Cajal body" for Q9BXT4, which is a lead, not evidence.)
- **GO:0003723 RNA binding.** Affinage asserts it. The evidence behind it is that *Tdrd1
  complexes* contain piRNAs and longer transcripts (zebrafish). That is complex composition.
  TDRD1 has no annotated RNA-binding domain; its extended Tudor domains do contain an OB-fold
  (IPR035437), so direct RNA binding is not implausible — but it is unproven, and GO:0003723
  would be asserting it.
- **A NEW process term for Piwi-protein localisation.** UniProt says "Required for the
  localization of Piwi proteins to the meiotic nuage", but that statement is
  `{ECO:0000250}` and, per the participation test, the entity that moves is the Piwi protein.
  The scaffolding TDRD1 actually performs is captured by the NEW molecular-function rows.
- **A NEW mitochondrion row.** PMID:39029469 reports that "TDRD1 is recruited to mitochondria by
  MILI". That is conditional recruitment of a soluble, cytosolically made protein to an
  organelle surface, with no transmembrane segment or tether in the sequence; the organelle
  policy keeps such a protein off organelle (and especially organelle-membrane) terms. Affinage
  lists GO:0005739 mitochondrion; I did not import it.

## 7. Ontology problem found: GO:0030719 and the oogenesis chain

`GO:0030719 P granule organization` has two direct parents (OLS): `GO:0006996 organelle
organization` and `GO:0007315 germ plasm assembly`. `GO:0007315` is itself `is_a GO:0007314
oocyte anterior/posterior axis specification`. So any gene annotated to GO:0030719 is, by GO's
own is_a chain, annotated to oocyte A/P axis specification and (further up) to `GO:0008358
maternal determination of anterior/posterior axis, embryo`. For mammalian TDRD1 this is false
twice over: mammals have no pole plasm or maternal A/P determination, and the one piece of
evidence that bears on it says intermitochondrial cement "is not a direct prerequisite for
oocyte development and fertility in mice".

There is no GO term for assembly of the intermitochondrial cement / pi-body:
QuickGO's text search for "intermitochondrial cement" returns only `GO:0071546 pi-body`
(and two unrelated cement-gland terms). `GO:1903863 P granule assembly` is a child of
GO:0030719 and inherits the same chain. This is an **ontology gap**, so it is recorded as a
`proposed_new_terms` entry and a `suggested_questions` entry, not as a source defect and not as
a `knowledge_gaps` entry (no wet-lab experiment would close it).

## 8. Phylogeny: what could and could not be checked

The IBA rows cite PANTHER node `PANTHER:PTN002741755`. `data.pantherdb.org` is blocked in this
environment, so `just phylo` cannot run, there is no `TDRD1-phylo.yaml`, and the node placement,
its seeds and the family alignment could not be inspected. No IBA row is overruled in this
review, so no tree extract is required; the missing-tree-evidence warning does not apply.

`interpro/panther/PTHR22948/` holds `PTHR22948-entries.csv` (41 representative proteins) and
`PTHR22948-metadata.yaml`. **There is no `PTHR22948-paint.tsv` in this checkout**, so the real
PAINT seed export is not available and no seed-list/date comparison against the GOA WITH/FROM
columns was possible. The entries file is a representative subset, not a PAINT extract, and is
cited only as a lead on family composition: it shows human TDRD1 (Q9BXT4), mouse Tdrd1
(Q99MV1) and zebrafish tdrd1 (Q58EK5) all in subfamily PTHR22948:SF4, alongside TDRD5, TDRD6,
TDRD7, TDRKH, TDRD15 and the Drosophila Tudor proteins tud, krimp and papi in other subfamilies.
The metadata file is marked `is_llm: true`, `is_reviewed_llm: false`, so its description is not
evidence.

WITH/FROM donors, resolved where I could (EBI Proteins API, since FlyBase's own host is not
reachable here): `FB:FBgn0031401` = *papi* (Q9VQ91), `FB:FBgn0033921` = *tej* (A1Z9P1),
`FB:FBgn0263974` = *qin* (Q9VE55). **`FB:FBgn0038191` could not be resolved** to a symbol with
the resources available here, and I have not guessed it. The MGI and ZFIN donor ids were read
off the GOA WITH/FROM column and are reproduced unchanged.

## 9. Comparator check for the NEW molecular-function rows

Before proposing `GO:0140034 methylation-dependent protein binding` I confirmed the query can
return positives and that the term is conventionally used for exactly this role. QuickGO,
exact term, taxa 9606/10090/7955/7227, experimental codes: 5 rows — human PHF20L1 (IPI,
PMID:24492612 and PMID:29358331), human L3MBTL3 (IPI, PMID:29691401), mouse Sgf29 (IDA,
PMID:35210392) and, decisively, **Drosophila *tud* (UniProtKB:P25823, IPI, PMID:19959991,
assigned by FlyBase)** — a multi-Tudor protein annotated for reading sDMA on a Piwi protein,
the same role in the same pathway. The term has 255 annotations overall (exact term).

`GO:0140693 molecular condensate scaffold activity` has 5062 annotations (exact term), so that
query returns positives too. Neither term is an ancestor or descendant of the other: GO:0140034
sits under GO:0140030 modification-dependent protein binding, GO:0140693 under GO:0030674
protein-macromolecule adaptor activity. GO:0140693's own parent GO:0030674 is deliberately not
proposed alongside it, which would be parent/child redundancy.

## 10. Defects recorded in this review

1. **ENSEMBL** — `GO:0045202 synapse` IEA on human TDRD1 (`DELETE_ROW`, OVER_PROPAGATION,
   PROBABLE). §4.
2. **SYNGO** — the mouse source row `UniProtKB:Q99MV1 is_active_in GO:0045202 IDA PMID:25211037`
   (`CHECK` on the qualifier, CONTEXT_NOT_ASSAYED, SUSPECTED). §4.
3. **AFFINAGE** — `GO:0005730 nucleolus` in the record's `localization` list
   (`DELETE_VALUE`, PROBABLE): nothing in the record's own narrative or its ten citations puts
   TDRD1 in the nucleolus; the nuclear body its one human citation describes is the Cajal body.
4. **AFFINAGE** — `GO:0008092 cytoskeletal protein binding` in `molecular_activity`
   (`DELETE_VALUE`, PROBABLE): no citation in the record concerns the cytoskeleton.
5. **AFFINAGE** — `GO:0003723 RNA binding` in `molecular_activity` (`CHECK`, SUSPECTED): rests
   on complex composition, not on demonstrated binding by TDRD1 (§6).
6. **AFFINAGE** — the record's 2022 finding row (PMID:35790000) names no species
   (`ADD`, CONFIRMED): the underlying abstract names none either, so the finding reads as if it
   were human.

Affinage's narrative and dated findings are otherwise accurate against the cached abstracts; I
checked each of the ten citations' claims. Its first sentence states the nuage/piRNA role
without a species although both supporting PMIDs are mouse work, which is a framing weakness
rather than a false statement.

## 11. Open questions

See `suggested_questions` in the review. The three I would put first: (i) does human TDRD1
assemble intermitochondrial cement in human testis, where no direct localisation has ever been
published; (ii) is the Cajal-body/snRNP role in prostate tumours a neomorphic consequence of
ectopic expression or a second, real activity of the same sDMA-reading surface; (iii) should GO
provide a germ-granule assembly term that does not descend from oocyte axis specification.
