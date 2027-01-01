# Notes for DANRE prg4b (F1REF9)

## 2026-12-13 first review

### How the source files were made

- `prg4b-uniprot.txt`: UniProt flat file for F1REF9 (TrEMBL, unreviewed, entry version 93,
  04-NOV-2026) from the EBI Proteins API, because rest.uniprot.org is blocked here.
- `prg4b-goa.tsv`: written by the repo's own `fetch_goa_data` against QuickGO (5 rows, all
  IEA). The stub review was seeded from it.
- PMID_27434666, PMID_35127702 and PMID_41022785 were not in `publications/` at the start and
  were cached here with `ai-gene-review fetch-pmid` (all three with PMC full text). The other
  UniProt RN papers (15520368, 26469318, 33163496, 33545089, 34722501, 34185526) are RefSeq
  sequence citations; none is about prg4b function and none is cited in the review.
- Not run here (hosts blocked): `just phylo`, the `--terms` ontology check. GO ids were
  checked against QuickGO instead (see below). No deep-research provider file exists; this
  notes file is not one.

### Protein

711 aa precursor; SignalP signal peptide 1..19; two N-terminal somatomedin B (SMB) domains
(20..59, 60..103); a long disordered, Pro/Thr/Ser-rich region (107..462) with tandem
"PAEDPTSP"-type repeats (the mucin-like, O-glycosylation-prone lubricating domain of
lubricin); a C-terminal hemopexin-like region (Pfam PF00045 x2). This is the domain
architecture of mammalian PRG4/lubricin (SMB x2, mucin-like domain, hemopexin), in shorter
form. PANTHER: PTHR22917:SF1 "PROTEOGLYCAN 4". PE 4 (predicted).

Paralogy: the teleost genome duplication produced prg4a (Dre2) and prg4b (Dre20); spotted gar
has one prg4 [source: PMID:27434666 "the teleost genome duplication (TGD) generated Prg4a and Prg4b found in extant teleosts"].

### Literature

Search: Europe PMC `prg4b AND zebrafish` (20 hits) and `(lubricin OR prg4) AND zebrafish`
(154 hits, mostly reviews or other species), 2026-12-13. Primary papers with prg4b data:

- Askary et al. 2016, eLife [PMID:27434666], full text read.
  - Expression: jaw joint-lining cells from 15 dpf through adulthood [source: PMID:27434666 "we find that the joint-lining cells of the zebrafish jaw express prg4b starting from 15 dpf and continuing throughout adulthood"]; not at 7 dpf [source: PMID:27434666 "Expression of prg4b was not detected in the jaw joint at earlier stages (7 dpf, data not shown)"]; also fin ray-scapula joint, liver,
    possibly ligaments [source: PMID:27434666 "Zebrafish also expressed prg4b outside of joints, including conserved expression with mammalian Prg4 in liver"]. prg4a is broadly cartilaginous, not
    joint-enriched [source: PMID:27434666 "In contrast, the related prg4a gene is not enriched at the jaw joint in either zebrafish or stickleback, instead showing expression throughout cartilage"].
  - Function (TALEN deletion alleles): no early joint defect [source: PMID:27434666 "zebrafish doubly mutant for prg4a and prg4b had no defects in the jaw joint at either 6 dpf or 1 mpf and no gross defects of the adult skeleton"]; progressive degeneration [source: PMID:27434666 "By 12 mpf, prg4a-/-; prg4b-/- zebrafish had multiple jaw joint abnormalities, including an acellular matrix at the joint surface, synovial hyperplasia, increased numbers of deep chondrocytes, and in some cases complete erosion of the joint surface accompanied by underlying bone defects"]; prg4b alone
    is sufficient for the phenotype [source: PMID:27434666 "prg4b but not prg4a single mutants displayed ray-scapula fin joint defects and a similar severity of jaw joint defects as double mutants at 12 mpf"]; OARSI grade 5 example is a prg4b single mutant [source: PMID:27434666 "Grade 5 – cartilage is completely lost, exposing the bone surface (12 mpf, prg4b-/-)."]. Conclusion [source: PMID:27434666 "Our data therefore support a specific requirement for zebrafish Prg4 homologs in the adult maintenance of joints with synovial-like morphology."]. The lubrication mechanism is an
    inference from mammals, not measured in fish [source: PMID:27434666 "We therefore asked whether expression of Prg4 orthologs by cells lining synovial-like joints in ray-finned fishes reflects a conserved requirement of lubricin protein in lubricating and hence maintaining these joints."]; the mammalian protein "encodes a lubricin proteoglycan that forms a
    cross-linked network with hyaluronan and Aggrecan".
- Smeeton et al. 2022, Front Cell Dev Biol [PMID:35127702], full text: prg4b marks the
  superficial chondrocyte cluster in adult jaw joint scRNA-seq [source: PMID:35127702 "The third major chondrocyte cluster expresses superficial-zone articular markers, including lubricin (prg4b), clusterin (clu), and versican (vcana)."].
- Blumenkrantz et al. 2025, Nat Commun [PMID:41022785], full text: prg4b used as the marker
  of regenerated lubricated joints [source: PMID:41022785 "we performed smFISH for prg4b, which encodes for a lubricating glycoprotein secreted by articular chondrocytes and synoviocytes"] [source: PMID:41022785 "regenerated articular cartilage expresses prg4b, the hallmark of superficial hyaline articular cartilage"].
- Other hits (PMID:37726321 ligament injury, PMID:41582829 tenocytes) use prg4b only as a
  cluster marker; not cited.

Conclusion for module context: prg4b is a late (juvenile/adult) marker and maintenance
factor of the jaw joint, not a joint-specification or joint-formation gene; no embryonic jaw
joint defect in mutants.

### InterPro2GO basis of the IEA rows

All three InterPro IEA rows come from IPR020436. Its InterPro entry (EBI InterPro API,
2026-12-13) is named "Somatomedin B domain, chordata" and maps to GO:0005044, GO:0030247
and GO:0006955. Its description reads, verbatim:
"Somatomedin B (SMB), a serum factor of unknown function, is a small cysteine-rich peptide,
derived proteolytically from the N terminus of the cell-substrate adhesion protein
vitronectin" and "The SMB domain of vitronectin has been demonstrated to interact with both
the urokinase receptor and the plasminogen activator inhibitor-1 (PAI-1)".
Nothing in the entry describes receptor activity, polysaccharide binding or an immune
response. Scavenger receptor activity (endocytic uptake of modified LDL and polyanionic
ligands) is a membrane-receptor function and is incompatible with a secreted, signal-peptide
mucin-like lubricant with no transmembrane segment. The GO:0016192 vesicle-mediated
transport row is a GOC inter-ontology inference from GO:0005044 and falls with it.
Human PRG4 (Q92954) and mouse Prg4 (Q9JM99) carry the same four IEA rows from the same
mapping (QuickGO, 2026-12-13); they are mapping artefacts, not lubricin biology.

### Comparators / conventions

- QuickGO, human PRG4: extracellular region (EXP, IEA), extracellular matrix (HDA, IBA
  is_active_in), ECM structural constituent conferring compression resistance (RCA). Mouse
  Prg4: extracellular region (IDA), and acts_upstream_of_or_within regulation of cell
  population proliferation, negative regulation of interleukin-6 production and
  hematopoietic stem cell proliferation (IMP). Zebrafish prg4b has no IBA rows at all and no ZFIN
  manual GO annotation, though PMID:27434666 (2016) has a clean IMP phenotype: a curation
  gap, not a declined annotation.
- GO:1990079 cartilage homeostasis is used for maintenance-of-cartilage mutant phenotypes
  (mouse Cytl1 and Idua IMP acts_upstream_of_or_within, COMP IDA) - QuickGO by term id, 84
  hits, so the query returns positives.
- GO:0030197 "extracellular matrix constituent, lubricant activity" exists and is used for
  mucins (MUC4, MUC5AC, MUC3A, MUC17 NAS/HDA) and statherin. It is absent from human PRG4,
  the archetypal joint lubricant; this looks like a gap in human too (suggested question).

### GO ids checked against QuickGO (2026-12-13), all live

GO:0005044 scavenger receptor activity; GO:0005576 extracellular region; GO:0006955 immune
response; GO:0016192 vesicle-mediated transport; GO:0030247 polysaccharide binding;
GO:1990079 cartilage homeostasis; GO:0030197 extracellular matrix constituent, lubricant
activity; GO:0031012 extracellular matrix; GO:0005540 hyaluronic acid binding.
Note: GO:0005615 extracellular space now resolves as obsolete in QuickGO, so it was not used.

### Could not check

- PANTHER tree / PAINT (no IBA rows exist anyway).
- Whether zebrafish Prg4b protein is actually glycosylated, secreted into the joint cavity,
  or binds hyaluronan: no protein-level data in zebrafish.
- ZFIN pages (zfin.org blocked).

## Second review fixes (2026-12-13)

- NEW GO:0030197 extracellular matrix constituent, lubricant activity (ISS): added with/from
  UniProtKB:Q92954 (human PRG4; accession, entry name PRG4_HUMAN and taxon 9606 confirmed in
  the EBI Proteins API) as `supporting_entities`.
- The activity now cites primary mammalian lubricin biochemistry found via Europe PMC and
  cached with fetch-pmid (both abstract-only): PMID:12441670 (Jay et al. 2001, friction
  assays on purified human/bovine lubricin, the MSF/PRG4 gene product; lubrication depends on
  O-linked glycans) and PMID:18067335 (Zappone et al. 2008, surface force apparatus on human
  lubricin brush layers). Both added to `references`.
- Removed from the row's supported_by: the authors' question from PMID:27434666 ("We therefore
  asked whether…"), which states a hypothesis, and the MobiDB-lite disordered-region feature,
  which does not speak to lubrication. Kept the orthology (TGD) quote and the PMID:41022785
  description of prg4b as a lubricating glycoprotein. The row clears the NEW bar on measured
  mammalian activity plus orthology, domain architecture and matching loss-of-function phenotype.
- QuickGO re-check (2026-12-13): human PRG4 Q92954 still carries no GO:0030197; the term has
  only 5 annotations corpus-wide.

### PR review fixes (2026-12-13)

- The lubricant activity ISS reason now says the with/from names the ortholog whose experimental data were reviewed, not an existing annotation on it.
