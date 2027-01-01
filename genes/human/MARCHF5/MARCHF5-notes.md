# MARCHF5 (human, UniProt Q9NX47) — review notes

Curation journal for `MARCHF5-ai-review.yaml`. Status DRAFT. All 72 GOA rows reviewed, covering 22
distinct GO terms; every row carries its own review block and rows sharing a term share a verdict.
Thirty-five of the rows are bare `GO:0005515` protein binding.

## What the gene is

A RING-CH (PHD/LAP) E3 ubiquitin ligase of the outer mitochondrial membrane, identified twice in 2006
as MITOL [source: PMID:16874301 "In this study, we have identified a novel mitochondrial ubiquitin ligase, designated MITOL, which is localized in the mitochondrial outer membrane."] and as MARCH-V
[source: PMID:16936636 "Here, we identified human membrane-associated RING-CH (MARCH)-V as a novel transmembrane protein of the mitochondrial outer membrane."]. Four transmembrane segments anchor it;
the N-terminal zinc finger faces the cytosol and carries the catalytic activity
[source: file:human/MARCHF5/MARCHF5-uniprot.txt "The RING-CH-type zinc finger domain is required for E3 ligase activity"].

Two substrate groups. Mitochondrial dynamics: FIS1, DNM1L and the mitofusins [source: PMID:16874301 "We found that MITOL associated with and ubiquitinated mitochondrial fission protein hFis1 and Drp1."], with
mitofusin-1 the substrate that accumulates on depletion [source: PMID:20103533 "Notably, a significant increase in Mfn1 level, but not Mfn2, Drp1 or hFis1 levels, was observed in MARCH5-depleted cells, indicating that Mfn1 is a major ubiquitylation substrate."]. Innate immune platforms: RIG-I
[source: PMID:31881323 "In an in vivo ubiquitination assay, MARCH5 transfers the Lys 48-linked polyubiquitin to Lys 193 and 203 residues of RIG-I."], MAVS [source: PMID:26246171 "Here we identify the mitochondria-resident E3 ligase, MARCH5, as a negative regulator of MAVS aggregates."], STING1
[source: PMID:37916870 "We show that MARCH5-mediated ubiquitination of STING prevents the oxidation-induced STING polymer formation."] and NLRP3 [source: PMID:37575012 "Mechanistically, MARCH5 interacts with the NACHT domain of NLRP3 and promotes K27-linked polyubiquitination on K324 and K430 residues of NLRP3."]. It
also generates mitochondria-derived pre-peroxisomes [source: PMID:39423819 "We report that the outer mitochondrial membrane (OMM)-associated E3 Ub ligase MARCH5 is vital for generating mitochondria-derived pre-peroxisomes."].

## Sources read

- `MARCHF5-uniprot.txt` (Q9NX47): FUNCTION (both entries), CATALYTIC ACTIVITY, PATHWAY, SUBUNIT,
  INTERACTION, SUBCELLULAR LOCATION with its disagreement note, TISSUE SPECIFICITY, DOMAIN, PTM,
  MISCELLANEOUS, and the RING-CH and transmembrane features. DE names, keywords and `DR GO` lines are
  cited as support nowhere.
- `publications/PMID_*.md` for all eighteen PMIDs on GOA rows. Full text is cached for twelve;
  14722266, 19549727, 19946888, 20103533, 31881323 are abstract-only, and each `reference_review`
  says so.
- QuickGO was queried for the obsolescence of GO:0070585 and its candidate successors, and for the
  ancestry behind each TOO_GENERAL call. Partner identities for the protein-binding rows were read
  from UniProt's REST service, one accession at a time.
- Related reviews at HEAD (`genes/human/NLRP3`, `PYCARD`, `CASP1`, `GSDMD`, `genes/mouse/Nlrp3`,
  `Casp1`) were consulted; the NLRP3 K27-ubiquitination row is the link to that batch.

## Calls worth recording

- **DENR / DRP1 alias collision.** Two IntAct-sourced protein-binding rows, on PMID:16874301 and
  PMID:16936636, name `UniProtKB:O43583` (DENR, whose alternative name is "Protein DRP1") where both
  papers studied dynamin-related protein 1 (DNM1L, O00429). Neither cached full text contains "DENR"
  or "density-regulated" (grep over both files returned zero hits), and PMID:16874301 already carries
  the DNM1L row beside the DENR one. Recorded as a `WRONG_WITH_FROM` source defect against IntAct,
  `REPOINT` to O00429, confidence **PROBABLE** — only the cached texts were searched, not figures, and
  UniProt's own INTERACTION list contains a DENR entry (NbExp=2) that may or may not rest on the same
  confusion. The rows are REMOVEd anyway under the protein-binding policy.
- **Fission direction conflict.** PMID:16874301 reports *fragmentation* on MITOL depletion;
  PMID:17606867 and PMID:20103533 report *elongation* on knockdown or RING mutation, with mitofusin-1
  accumulating. UniProt reads the gene as a positive regulator of fission. `GO:0090141` is ACCEPTed
  with the conflict stated in its `reason`, and `GO:0090140` is TOO_GENERAL against it rather than
  kept as the safe unsigned term; the choice is put to curators as a question.
- **Obsolete `GO:0070585`.** Verified obsolete against QuickGO, as are GO:0072655 and GO:1903214, so no
  replacement could be proposed; and the evidence (PMID:17606867) is about MARCH5 controlling where
  Drp1 accumulates, which the accepted fission rows already carry. MARK_AS_OVER_ANNOTATED, not MODIFY.
- **Opposite signs on immune signalling.** The gene degrades RIG-I and MAVS (`GO:0039532` ACCEPT) and
  sustains STING1 (`GO:0141111` ACCEPT). Both are accepted: different substrates, different chain
  types, no contradiction. A per-substrate GO-CAM is suggested as the cleaner representation.
- **Locations.** Mitochondrion (root) and mitochondrial outer membrane are both ACCEPTed under the
  root-organelle policy. The peroxisomal membrane is ACCEPTed on the 2024 biogenesis work (induced
  redistribution, ligase-dead accumulation on pre-peroxisomes). The ER and ER membrane rows are
  KEEP_AS_NON_CORE: the localisation survey used tagged overexpressed constructs and UniProt records
  that another group found the protein only in mitochondria, though the STING1 substrate does sit in
  the ER membrane. `GO:0016020` membrane is TOO_GENERAL against those three.
- **No `NEW` rows.** Peroxisome biogenesis has no process row on this gene. The participation test is
  genuinely unsettled — it is not established which substrate the ligase acts on to make
  pre-peroxisomes — so the gap is raised as a question instead of annotated.

## Limits of this review

- No provider deep research file exists for this gene and none was generated.
- No PANTHER tree: `data.pantherdb.org` is blocked, so `MARCHF5-phylo.yaml` does not exist and no node
  placement is asserted. All four IBA rows are accepted or marked TOO_GENERAL, so none needed tree
  evidence.
- The five abstract-only papers were not read in full; no experimental row is overruled on their basis.
