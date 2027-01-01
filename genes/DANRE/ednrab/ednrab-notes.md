# Notes for DANRE ednrab

## 2026-12-13 first review

### Gene and accession

- UniProt A0A8M1P7F8 (A0A8M1P7F8_DANRE, unreviewed TrEMBL, 408 aa, PE 3 inferred from
  homology), gene `ednrab` (ZFIN:ZDB-GENE-040426-2364, NCBI Gene 405866, chromosome 23).
  The EBI Proteins API returns only this one TrEMBL entry for gene ednrab in taxon 7955.
- NCBI Gene (E-utilities esummary, checked 2026-12-13) gives the description
  "endothelin receptor type Ab" and the alias `zgc:85942` only; the older name `ednra1` is
  not listed there. The mapping to the older name comes from Gordon et al. 2015
  [source: PMID:25772936 "ednraa (previously known as ednra2 ) and ednrab (previously known as ednra1 )"].
  So ednrab is the "ednra1" of Nair et al. 2007, whose single knockdown fuses the jaw joint.

### How the source files were made

Provided by the coordinator (not re-fetched): `ednrab-uniprot.txt` from the EBI Proteins API
(rest.uniprot.org is blocked here), entry version 22 (04-NOV-2026); `ednrab-goa.tsv` from the
repo's `fetch_goa_data` against QuickGO (18 rows). Publications for all GOA and UniProt PMIDs
were already cached (PMID:25058015 was not cached and is not used).

Not run here: `just phylo` (PANTHER host blocked) and the `--terms` ontology check. GO ids I
authored were checked against QuickGO's ontology endpoint (all live, labels match):
GO:0004962 endothelin receptor activity, GO:0086100 endothelin receptor signaling pathway,
GO:0005886 plasma membrane, GO:0051216 cartilage development, GO:0048703 embryonic
viscerocranium morphogenesis, GO:0060272 embryonic skeletal joint morphogenesis.
zfin.org, rest.ensembl.org and alliancegenome.org are blocked by the proxy, so the ZFIN
morpholino and genotype records could not be opened.

### Sequence features (UniProt record, computational)

Signal peptide 1-23 (SignalP), seven Phobius TM helices (68-92, 104-130, 150-168, 180-205,
243-270, 291-309, 339-359), PROSITE GPCR family 1 profile 84-356, InterPro IPR002175 (ETA
receptor), IPR000499 (endothelin receptor), IPR000276 (rhodopsin-like GPCR), PRINTS
PR00570 ENDOTHELINAR, PANTHER PTHR46099:SF2. The FUNCTION, SUBUNIT and SUBCELLULAR LOCATION
comments are ARBA predictions and are not used as support. Identity to human EDNRA is 72%
[source: PMID:25772936 "EDNRA has two known orthologs in zebrafish: Ednraa (73% identity to human EDNRA protein) and Ednrab (72% identity)."].

### Morpholino identity (resolves the question raised in the ednraa review)

The ednraa review asked which gene each Nair et al. 2007 morpholino (ZFIN
ZDB-MRPHLNO-070829-1 and -2) targets. Findings here:

1. Gordon et al. 2015 gives both sequences
   [source: PMID:25772936 "MO sequences are as follows: ednraa 5′-ATCAGACTTTTCTTTACCTGCTTAA-3′ and ednrab 5′-AGTGGTGTGTTCACCTGTTTGAGGT-3′."]
   and says they are the Nair et al. splice-blocking morpholinos
   [source: PMID:25772936 "Splice-blocking MO antisense oligonucleotides against the two orthologs of EDNRA"].
2. I fetched genomic sequence from NCBI E-utilities (efetch, nuccore NC_141043.1:49545000-49561500
   for ednrab, a minus-strand gene; NC_141021.1:39026500-39066000 for ednraa, a plus-strand gene;
   GRCz13ab) and searched each morpholino and its reverse complement with a short script.
   The AGTGG morpholino is complementary to the ednrab transcript (its sequence appears on the
   plus strand at offset 7259 of the ednrab window, inside the sequence
   CAGTGGCCAGTGGTGTGTTCACCTGTTTGAGGTGTTCGCTCAGG, at a CAG|GTG exon-intron junction) and has no
   match in the ednraa window; the ATCAGA morpholino's reverse complement is in the ednraa window
   (offset 29676) and not in the ednrab window. So the sequences go with the genes as Gordon et al.
   state.
3. Hisano et al. 2013 used a single "Ednra-MO", and it is the ednrab sequence
   [source: PMID:23951404 "Ednra-MO, 5′- AGTGGTGTGTTCACCTGTTTGAGGT-3′"].
   ZFIN annotated that paper to ednrab with ZDB-MRPHLNO-070829-1 in the WITH field (QuickGO by
   reference, 2026-12-13: ednrab GO:0003319 and GO:0048703 IGI with ZDB-GENO-140411-5 and
   ZDB-MRPHLNO-070829-1; the same pair also on fn1a). The genotype record could not be opened, so
   it is not certain that ZDB-GENO-140411-5 is the fn kt259 mutant alone: QuickGO also has an
   s1pr2 IMP row (GO:0003319, PMID:23951404) whose only WITH is that genotype, so it may be a
   compound genotype (second review, 2026-12-13).
4. Therefore ZDB-MRPHLNO-070829-1 is very probably the ednrab (ednra1) morpholino and
   ZDB-MRPHLNO-070829-2 the ednraa (ednra2) morpholino.
5. QuickGO by reference for PMID:17166927 returns three IMP cartilage development rows, all on
   ednraa (B3DLG5 and A0AC58JL85): 070829-1 alone, 070829-2 alone, and both. There is no ednrab
   row from Nair et al. 2007 at all. If point 4 holds, the ednraa row with 070829-1 alone
   records the Ednra1 (= ednrab) single knockdown, the jaw-joint fusion, on the wrong paralog,
   and ednrab lacks the annotation for its best-known single-gene phenotype.

This is a strong lead (three independent lines agree: sequences in two papers, genomic match,
ZFIN's own ednrab row for a paper that used only that sequence), but the ZFIN morpholino record
itself was not opened, so it is not asserted as a confirmed defect on ednrab. It is the basis of
the NEW joint-morphogenesis row below and of a suggested question. The ednraa review was not
edited (instructions); this finding is reported to the coordinator.

### Literature

**Craniofacial (pharyngeal arch) patterning: the gene's best-supported role**
- Nair et al. 2007 (abstract only; no open-access copy) cloned ednra1 and ednra2 and found
  both expressed in skeletogenic neural crest
  [source: PMID:17166927 "both of which are expressed in skeletal progenitors in the embryonic neural crest"].
  Single ednra1 knockdown fuses the jaw joint, and double knockdown removes the lower jaw
  [source: PMID:17166927 "Knockdown of Ednra1 leads to fusions between upper- and lower-jaw cartilages, whereas the combined loss of Ednra1 and Ednra2 eliminates the lower jaw"].
  ednra1 is also expressed in the surface ectoderm in an edn1-dependent manner
  [source: PMID:17166927 "This ectoderm also expresses ednrA1 in an edn1-dependent manner, suggesting that edn1 autoregulates its own expression."].
- Clouthier et al. 2010 review (full text) interprets this: ednra1 alone patterns the
  intermediate (joint) domain
  [source: PMID:20684004 "morpholino knockdown of ednra1 alone only disrupts intermediate arch patterning"]
  [source: PMID:20684004 "ednra1 is expressed in NCC-derived mesenchyme and the overlying ectoderm while ednra2 is expressed only in the NCC-derived mesenchyme"].
- Gordon et al. 2015 (full text): ednraa + ednrab double morphants shorten or lose Meckel's
  cartilage, phenocopying edn1, and human EDNRA mRNA rescues
  [source: PMID:25772936 "MO knockdown of both EDNRA orthologs in zebrafish recapitulated the reported loss of function of edn1"]
  [source: PMID:25772936 "We observed a significant rescue of the morphant phenotype by co-injecting both MOs with mRNAs encoding wild-type human EDNRA"].
- Hisano et al. 2013 (full text): the ednrab morpholino in fn (fibronectin) mutants disorganises
  the ventral pharyngeal arch
  [source: PMID:23951404 "Further, a disorganization of the ventral pharyngeal arch arrangement in Ednra-MO injected fn embryos (n = 10) was observed relative to that of Ednra-MO injected wild-type embryo (n = 7"].
  Hearts are normal with the morpholino alone, and only slightly worse in fn mutants
  [source: PMID:23951404 "Heart morphology seemed normal when Ednra-MO (10 ng) was injected into wild-type embryos (n = 13), while cardiac defects in Ednra-MO injected fn embryos (n = 11) were slightly more severe than those of fn embryos"].
  The abstract and conclusion state only the pharyngeal interaction.
- Barske et al. 2018 (full text): ednrab expression in the arches is unchanged in nr2f2;nr2f5
  mutants [source: PMID:29358039 "the Edn1 receptors were either unchanged (ednrab) or reduced (ednraa)"].
- Kanai et al. 2025 (full text): Gq/11 (gna11a/gna11b) loss phenocopies edn1 and ednraa+ednrab
  morphants [source: PMID:40171762 "larvae injected with morpholinos targeting ednraa and ednrab"],
  and [source: PMID:40171762 "Ednra signaling is mediated by heterotrimeric G proteins"].

**Pigmentation**
- Camargo-Sosa et al. 2019 used the ednrab morpholino as a negative control: it caused no
  pigment phenotype, unlike ednraa
  [source: PMID:30811380 "the ednrab morpholino (ednrab-MO; S1 Table; [20]), neither of which resulted in ectopic pigment cells, nor any other disruption to the early larval pigment pattern"].
  No ednrab mutant has been described. The endothelin pigment role in mammals is Edn3/Ednrb
  [source: PMID:20684004 "Edn3/Ednrb signaling is required for normal patterning of melanoblasts and enteric neurons derived from NCCs"].

**Vascular physiology, enteric nervous system**: no zebrafish study of ednrab in vasoconstriction,
blood pressure, circulation or enteric neurons was found (Europe PMC queries "ednrab",
'"ednra1" AND zebrafish', '(ednrab OR ednra1) AND (mutant OR crispr) AND zebrafish',
2026-12-13; hits were craniofacial, transcriptome atlases, fin regeneration and reviews).
Vascular expression of ednrab was not found reported. The vascular rows rest only on
conservation with mammalian EDNRA.

**Mutants**: no ednrab mutant allele was found in the literature; all functional data are
morpholino-based.

### Comparator check for the NEW joint row

QuickGO, taxon 7955, exact term usage, 2026-12-13: GO:0060272 embryonic skeletal joint
morphogenesis has 16 rows, including nkx3-2 IMP (PMID:34411150) and gja1 IMP; GO:0072498
embryonic skeletal joint development has irx7 and irx5a (PMID:26555055), evx1 and wnt16. So
ZFIN does annotate jaw-joint phenotypes of patterning genes to joint terms (the query returns
positives). The barx1 review in this batch proposes a joint term on the same reasoning.

### Decisions in brief

- Core: endothelin receptor activity, endothelin receptor signalling, plasma membrane;
  pharyngeal arch (viscerocranium, cartilage) patterning, with a gene-specific role in the
  jaw joint.
- MODIFY: GPCR signalling pathway IEA to endothelin receptor signaling pathway (row's own
  InterPro ETA signature), as for ednraa.
- TOO_GENERAL: signal transduction, membrane.
- Non-core: the vascular IBA/IEA/ARBA rows (conservation only).
- MARK_AS_OVER_ANNOTATED: developmental pigmentation IBA (ednrab morpholino has no pigment
  phenotype; the node's pigment seeds are Ednrb and ednraa); cardioblast migration IGI (heart
  normal with the morpholino alone, only "slightly more severe" in fn mutants, not claimed in
  the abstract or conclusion).
- REMOVE: enteric nervous system development IEA (family-level IPR000499 mapping reflecting the
  Edn3/Ednrb branch), consistent with ednraa.
- NEW: GO:0060272 embryonic skeletal joint morphogenesis, acts_upstream_of_or_within, IMP,
  PMID:17166927 (Ednra1 single knockdown fuses the jaw joint).

### Validation

`ai-gene-review validate --verbose` passes with no errors. The one remaining warning
asks for the PANTHER tree (`just phylo`) behind the developmental pigmentation IBA row marked
MARK_AS_OVER_ANNOTATED; the PANTHER host is blocked here, so the verdict rests on the
ednrab-specific morpholino result and the node's seeds, and says so in its reason. The other
warning is uv's own deprecation message on stderr. `record_section` values were filled with
`ai-gene-review backfill-record-sections`. The quotes in these notes were checked against the
cached publications (whitespace-normalised substring match).

## Second review fixes (2026-12-13)

- Second core function now lists GO:0048703 and GO:0060272 (the NEW joint row); GO:0051216 was
  dropped from core.
- GO:0051216 IGI PMID:25772936: ACCEPT -> KEEP_AS_NON_CORE (sibling-gene cartilage convention).
- GO:0003319 cardioblast migration IGI PMID:23951404: MARK_AS_OVER_ANNOTATED -> KEEP_AS_NON_CORE
  in deference to the curator, keeping the caveat that the heart effect is only "slightly more
  severe" in a sensitized background and not claimed in the abstract or conclusion.
- Softened the claim that ZDB-GENO-140411-5 is the fn mutant (see point 3 above).
- The ednraa review has since been edited by the second review: its 070829-1 row is UNDECIDED
  with a PROBABLE wrong-gene query to ZFIN naming ednrab, which the NEW joint row's reason now notes.

### PR review fixes (2026-12-13)

- The developmental pigmentation IBA row (GO:0048066) is now UNDECIDED rather than
  MARK_AS_OVER_ANNOTATED. Whether it is over-annotation depends on whether ednrab sits inside
  the clade the seeds (mouse and rat Ednrb, zebrafish ednraa) span, which only the PANTHER tree
  can show, and `just phylo` could not run here. The morpholino result still points towards
  over-annotation; settle the row once the tree can be read.
