# uvrA (UvrABC system protein A) — Pseudomonas putida KT2440 (PSEPK)

UniProt: Q88QK7 (UVRA_PSEPK); Gene: uvrA / PP_0483; 944 aa; Reviewed/Swiss-Prot.
Evidence level: PE 3 (Inferred from homology). All GO annotations are IEA derived from
HAMAP-Rule MF_00205, UniRule UR000101266, ARBA, and InterPro. No P. putida-specific
experimental UvrA publication is cached; the only reference is the genome paper
[PMID:12534463], which does not contain UvrA functional assertions. Supporting text is
therefore drawn from the UniProt record and homology-based family knowledge.

## FUNCTION
- UvrA is the DNA-damage-recognition subunit of the bacterial nucleotide excision repair
  (NER) UvrABC system. [source: file:PSEPK/uvrA/uvrA-uniprot.txt "The UvrABC repair system catalyzes the recognition and processing of DNA lesions."] (UniProt)
- It is an ATP-dependent DNA-binding protein. [source: file:PSEPK/uvrA/uvrA-uniprot.txt "UvrA is an ATPase and a DNA-binding protein."] (UniProt)
- A UvrA2UvrB2 damage-recognition complex scans duplex DNA for helix-distorting
  abnormalities; once UvrB verifies a lesion, the UvrA subunits dissociate, handing off to
  UvrB/UvrC for incision. [source: file:PSEPK/uvrA/uvrA-uniprot.txt "A damage recognition complex composed of 2 UvrA and 2 UvrB subunits scans DNA for abnormalities. When the presence of a lesion has been verified by UvrB, the UvrA molecules dissociate."] (UniProt)
- ATP binding and hydrolysis are mechanistically central: UvrA contains two ABC-ATPase
  (P-loop NTPase) nucleotide-binding domains whose ATP binding/hydrolysis cycle drives
  damage recognition and loading of UvrB. The protein contains two tandem ABC transporter
  domains (residues 309-586 and 606-936) and two ATP-binding P-loops (residues 31-38 and
  639-646). [source: file:PSEPK/uvrA/uvrA-uniprot.txt "DOMAIN 309..586 ... ABC transporter 1"] (UniProt) [source: file:PSEPK/uvrA/uvrA-uniprot.txt "BINDING 31..38 ... /ligand= ... ATP"] (UniProt)

## SUBUNIT
- Forms a heterotetramer (UvrA2UvrB2) with UvrB during the search for lesions.
  [source: file:PSEPK/uvrA/uvrA-uniprot.txt "Forms a heterotetramer with UvrB during the search for lesions."] (UniProt)

## COFACTOR / METAL
- Binds zinc via two C4-type zinc fingers (residues 253-280 and 739-765), structural
  metal sites typical of the UvrA family. [source: file:PSEPK/uvrA/uvrA-uniprot.txt "ZN_FING 253..280 ... C4-type"] (UniProt)
  Keywords: Zinc, Zinc-finger, Metal-binding. [source: file:PSEPK/uvrA/uvrA-uniprot.txt "... Metal-binding; ... Zinc; Zinc-finger."] (UniProt)

## LOCALIZATION
- Cytoplasmic. [source: file:PSEPK/uvrA/uvrA-uniprot.txt "SUBCELLULAR LOCATION: Cytoplasm"] (UniProt)

## FAMILY
- Belongs to the ABC transporter superfamily, UvrA family (despite the ABC-transporter
  fold, UvrA is not a membrane transporter). [source: file:PSEPK/uvrA/uvrA-uniprot.txt "Belongs to the ABC transporter superfamily. UvrA family."] (UniProt)
- HAMAP family MF_00205 (UvrA); TIGRFAM TIGR00630 (uvra); PANTHER PTHR43152.

## Curation reasoning
- Core MF: ATP binding (GO:0005524), ATP hydrolysis activity (GO:0016887), damaged-DNA /
  DNA binding, excinuclease ABC activity (GO:0009381).
- Core BP: nucleotide-excision repair (GO:0006289).
- "DNA repair" (GO:0006281) is a broad parent of NER; "DNA damage response" (GO:0006974)
  is broader still — both over-annotated when GO:0006289 is present.
- "catalytic activity" (GO:0003824) is an uninformative root-level MF — over-annotated when
  ATP hydrolysis activity / excinuclease ABC activity are present.
- "zinc ion binding" (GO:0008270) is supported by the C4 zinc fingers but is a structural
  metal-binding role, non-core relative to the repair functions.
- "DNA binding" (GO:0003677) is a valid generic parent of the damaged-DNA-binding activity
  that UvrA enables; kept but generic.
- ATP binding/hydrolysis: although they are "broad" P-loop NTPase terms, ATP binding and
  hydrolysis are the mechanistic engine of UvrA's ABC-ATPase damage-recognition cycle, so
  they are accepted as core rather than marked over-annotated.

## Re-check (2026-11-10, Claude (AI-assisted))
- Re-reviewed alongside the new E. coli UvrA review (genes/ECOLI/uvrA, P0A698) so shared
  terms carry the same actions.
- General-but-correct rows (catalytic activity, DNA repair, DNA damage response,
  cytoplasm) changed from MARK_AS_OVER_ANNOTATED/ACCEPT to MODIFY with specific
  replacements (ATP hydrolysis activity; nucleotide-excision repair; cytosol), matching
  the E. coli review; every row now has a verbatim supported_by.
- Replaced the UniProt keyword quote ("Zinc-finger") on zinc ion binding with the E. coli
  ortholog's curated note [source: file:ECOLI/uvrA/uvrA-uniprot.txt "Binds about 2 zinc atoms/molecule."] (UniProt P0A698).
- Damage-specific DNA binding is supported by the E. coli ortholog
  [source: PMID:19208636 "AFM analysis of UvrA bound to a DNA substrate containing a defined lesion revealed that ATP is not required for damage detection."];
  SOS-regulon membership by E. coli evidence
  [source: PMID:19183285 "The SOS regulon includes the uvrA and uvrB genes involved in the nucleotide excision repair (NER) pathway"].


## 2026-12-18 NER module audit

Rewrote the GO:0009381 rationale around recognition/loading, lesion positioning, and UvrC incision chemistry; the imported `enables` qualifier is not evidence. The core contribution to the assembled excinuclease remains explicit. Machine-derived annotation fields and family placements are unchanged.

SOS response is UNDECIDED: PMID:17933893 was refreshed through the publication fetcher and its body read, but the extracted Table 1 omits the gene-level entries. Neither E. coli regulation nor P. aeruginosa noninduction establishes this KT2440 assignment. No negative claim is inferred from missing table data.


## 2026-12-19 PR #8913 review follow-up

Removed the contradictory qualifier disclaimer from the GO:0009381 rationale; the biochemical division of labor and retained core contribution remain unchanged.

Read the publisher Figure 1 and Table 1 of [PMID:17933893](https://journals.asm.org/doi/10.1128/jb.01213-07). Neither names uvrA/PP_0483; absence from this panel is insufficient to assert absent SOS regulation. A structured FIND_SUPPORT request now asks for target-specific expression/promoter evidence. SOS response remains UNDECIDED.
