# dlx3b notes (DANRE, UniProtKB:Q01702)

## 2026-12-13 session log

- Source files were prepared before this session: `dlx3b-uniprot.txt` from the EBI Proteins API
  (rest.uniprot.org is blocked here), `dlx3b-goa.tsv` from the repo's fetch_goa_data against QuickGO
  (56 rows), and the stub review seeded from every GOA row. fetch-gene was not re-run.
- No deep-research file was generated (none requested). Literature was read by hand from the cached
  GOA papers plus Europe PMC REST searches: `dlx3b AND zebrafish` (221 hits, first 100 titles
  scanned) and `(dlx3b OR "Dlx3b") AND zebrafish AND (ChIP OR "chromatin immunoprecipitation" OR
  "binding site" OR EMSA OR "gel shift" OR "direct target")` (53 hits; none reports a Dlx3b binding
  assay in zebrafish).
- Newly cached: PMID:1352984 and PMID:7911517 (UniProt references, abstract only; they were not in
  the cache despite the brief), PMID:19007769 (Esterberg & Fritz 2009, full text) and PMID:37272628
  (Ezhkova et al. 2023, full text).
- Full text cached: PMID:17239227, 20573696, 23078916, 28751305, 30186115, 32117623, 19007769, 37272628.
  Abstract only: PMID:12070088, 12668634, 15188428, 15459102, 15604103, 15581883 (PMC4027963 author
  manuscript returned HTTP 500 from Europe PMC fullTextXML), 15728669, 16678149, 23571216, 24089471.
- WITH/FROM ids checked with the EBI Proteins API: ZDB-GENE-040704-30 = bambib (Q6GQM7),
  ZDB-GENE-990415-50 = dlx4b (Q98878), ZDB-GENE-001103-1 = sox9a (Q9DFH2),
  ZDB-GENE-980526-280 = dlx3b itself (UniProt AGR cross-reference). ZFIN and the Alliance API are
  blocked here, so morpholino and genotype ids (ZDB-MRPHLNO-*, ZDB-GENO-*) were not resolved.
- Core-function GO ids checked on QuickGO (all live, labels match): GO:0000981, GO:0006357,
  GO:0005634, GO:0043049, GO:0030910, GO:0042667, GO:0060119, GO:0048703. GO:0043049 otic placode
  formation is part_of GO:0030916 otic vesicle formation and GO:0071599 otic vesicle development, so
  the vesicle rows are correct parents.
- PANTHER trees (`just phylo`) could not be run here; IBA verdicts say so.

## Naming and paralogs

- Old names: dlx3 = dlx3b; dlx7 = dlx4b, its bigene-cluster partner
  [source: PMID:12070088 "including dlx3 and dlx7, two transcription factors that share a homoeobox domain similar in sequence to the Drosophila Distal-less gene"].
  [source: PMID:20573696 "Because dlx4b is in the same bi-gene cluster as dlx3b"].
- Almost every loss-of-function experiment removes dlx3b together with dlx4b (morpholinos, b380
  deletion, CRISPR deletion of the whole locus). Single-gene data: dlx3b is "necessary and
  sufficient" in the 2002 MO study, and single dlx3b morphants lose the utricular otolith
  [source: PMID:30186115 "Most dlx3b morphants lacks their utricular otolith, while dlx4b morphants retain both otoliths."].
  The only single-gene dlx3b mutant found is a TALEN frameshift used for tooth/bone
  [source: PMID:32117623 "This dlx3b mutation introduced a frameshift and premature stop codon, shortening the protein sequence to 189 aa in total."].

## Protein

- 269 aa, homeodomain 125-184, distal-less family; nuclear location by ProRule only
  (UniProt Q01702, PE 2 transcript level). No experimental subcellular localisation found.
- Evidence it works through homeodomain target binding:
  [source: PMID:15581883 "activity by repressing the ability of dlx-homeodomain to bind to downstream targets (EnR-dlx3bhd mRNA; dlx3b homeodomain fused to Engrailed transcriptional repressor domain)"].
  Target genes: cv2 [source: PMID:19007769 "We demonstrate that dlx3b/4b assist in establishing the PPR through the transcriptional regulation of the BMP antagonist cv2."],
  bambib [source: PMID:24089471 "are required for the expression of a cell-autonomous BMP inhibitor, Bambi-b"],
  many OEPD genes [source: PMID:37272628 "we here reveal numerous genes regulated by the distal-less homeodomain transcription factors Dlx3b and Dlx4b (Dlx3b/4b)"].
- The IPI (sequence-specific DNA binding, with bambib) from PMID:24089471 rests on an assay that is
  not in the abstract; accepted on curator deference.

## Expression

- Earliest dlx gene: [source: PMID:7911517 "Among the three genes, dlx3 alone is expressed during gastrulation."]
- Pre-otic ectoderm, later otic epithelium: [source: PMID:1352984 "Cells in the ectoderm express dlx-3 before induction of the otic vesicle, suggesting that dlx-3 has an early function in this process."]
- Olfactory precursors: [source: PMID:7911517 "Presumptive precursor cells of the olfactory placodes express dlx3 and dlx4 but not dlx2."]
- Neural plate border / preplacodal stripe: [source: PMID:17239227 "Expression of the homeobox gene, dlx3b, is initiated at the beginning of gastrulation on the future ventral side of the embryo and together with dlx4b, is restricted in late gastrula stage embryos to a stripe corresponding to cells of the future neural plate border."]
- Upstream regulation: BMP, indirectly [source: PMID:17239227 "We demonstrate that neither dlx3b nor foxi1 is activated by Fgf signaling, but rather BMP signaling regulates dlx3b indirectly and foxi1 directly."];
  Tfap2a/c-Foxi1-Gata3 network [source: PMID:23078916 "Expression of dlx3b, the earliest known marker of PPE specification, was also reduced in tfap2a/c morphants"].
- Pharyngeal arches, intermediate domain, plus ectoderm [source: PMID:20573696 "Arch mesenchymal expression of dlx3b and dlx4b is also restricted to the intermediate domain."].

## Function

### Preplacodal region and otic/olfactory placodes (core)
- [source: PMID:12070088 "We demonstrate that dlx3 is necessary and sufficient for proper otic and olfactory placode development."]
- [source: PMID:12070088 "dlx3 and dlx7 act in concert and their importance in placode formation is only revealed by inactivating both paralogs"]
- Fgf-independent arm: [source: PMID:12668634 "Expression of sox9a but not dlx3b, dlx4b or sox9b requires Fgf3 and Fgf8."]
- Parallel to foxi1: [source: PMID:15188428 "Depletion of both foxi1 and dlx3b results in a complete ablation of otic placode formation."]
  [source: PMID:15459102 "pax8 expression and pax2a expression are regulated by two independent factors, Foxi1 and Dlx3b, respectively."]
- Competence: [source: PMID:17239227 "Taken together, our results show that either Foxi1 or Dlx3b is required for cells to be competent to respond to Fgf8 signaling and subsequently form the ear."]
- PPR via BMP attenuation: [source: PMID:19007769 "Ectopic expression of either dlx3b or cv2 is sufficient to drive PPR marker expression."]
- Null mutant confirms the MO phenotype: [source: PMID:28751305 "However, consistent with morpholino-mediated knockdown, mutant embryos showed a delayed onset of pax2a, resulting in compromised otic induction and subsequent otic vesicle hypoplasia"].

### Sensory lineage of the ear (core)
- [source: PMID:23571216 "loss of Dlx3b/4b inhibits hair cell but not neuronal precursor formation"]
- [source: PMID:28751305 "However, we find that dlx3b/4b mutants only impair the formation of early-born hair cells (also known as tether cells) required for seeding and anchoring the formation of otoliths, whereas later-forming sensory hair cells are present."]
- Atoh1b is downstream: [source: PMID:37272628 "Finally, we show that ectopic Atoh1b expression can rescue early sensorigenesis even in the absence of Dlx3b/4b."]

### Pharyngeal arch intermediate domain (core, with dlx4b and dlx5a)
- [source: PMID:20573696 "knockdown of three intermediate-domain restricted genes dlx3b, dlx4b and dlx5a results in intermediate-domain-specific defects"]
- [source: PMID:20573696 "The jaw joint expression of trps1 and nkx3.2 requires dlx3b/4b/5a function, and expands in hand2 mutants."]

### Non-core roles
- Rohon-Beard and trigeminal sensory neurons [source: PMID:15581883 "Inhibition of dlx3b and dlx4b protein and activity resulted in the reduction or complete loss of Rohon-Beard (RB) sensory neurons and trigeminal (TG) sensory placodes."]
- Pituitary placode size [source: PMID:15728669 "dlx3b and dlx4b are required to restrict pituitary placode size"]
- Tooth mineralization, spine [source: PMID:32117623 "SEM revealed morphological surface changes in pharyngeal teeth enameloid, accompanied by a decrease in the mineral content detected by EDS."]

## Review decisions in brief

- MF/CC/transcription rows (IBA, IEA, IPI): ACCEPT.
- Otic placode/vesicle, olfactory placode, hair-cell fate/development, viscerocranium rows: ACCEPT.
- Otic vesicle morphogenesis, otolith, cartilage, skeleton, epithelial differentiation, nervous
  system/neuron/trigeminal, endocrine, eye, tooth, bone: KEEP_AS_NON_CORE.
- Lens fiber cell differentiation (PMID:15728669, abstract only, no lens-fiber statement): UNDECIDED.
- No NEW rows: the strongest candidate, negative regulation of BMP signaling (via cv2/bambib
  transcription), is indirect and rests on combined dlx3b/4b knockdown; raised as a question instead.

## Could not verify

- Full texts of PMID:15728669 (lens/eye claims), 16678149 (which dlx morpholinos and what cartilage
  phenotype), 24089471 (assay behind the DNA-binding IPI), 15581883, 12070088 and 23571216.
- PANTHER/PAINT node placement for the five IBA rows.
- ZFIN morpholino/genotype ids.
- Weberian ossicles: Europe PMC `dlx3b AND (weberian OR ossicle*)` gave 7 hits, all craniofacial/jaw
  patterning papers matching on "ossicle" in passing; none studies dlx3b in the Weberian apparatus
  (titles only were screened).

## 2026-12-13 changes after the second (independent) review

- GO:0042667 auditory receptor cell fate specification (IGI, PMID:23571216): ACCEPT -> MODIFY to
  GO:0060120 inner ear receptor cell fate commitment (the affected tether hair cells are utricular and
  saccular, not auditory only); GO:0042667 removed from core_functions, which keep GO:0060119.
- GO:0030916 otic vesicle formation (6 rows, PMID:15188428, 17239227) and GO:0071599 otic vesicle
  development (2 rows, PMID:12070088): ACCEPT -> KEEP_AS_NON_CORE, matching foxi1 and fgf3 (vesicle is a
  downstream readout of placode induction, which stays core).
- GO:0003677 DNA binding (IEA): ACCEPT -> TOO_GENERAL (GO:0000978 and GO:0043565 are accepted).
- GO:0043565 (IPI, PMID:24089471): summary and reason reworded so the binding claim is the curator's
  call; the cached abstract shows only that bambib expression needs Dlx3b/4b.
