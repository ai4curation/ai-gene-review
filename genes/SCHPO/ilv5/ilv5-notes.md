# ilv5 (SPBC56F2.12, UniProt P78827) notes

- Ketol-acid reductoisomerase (EC 1.1.1.86), ortholog of S. cerevisiae ILV5. [source: PMID:35325114 "by acetohydroxyacid reductoisomerase, which is predicted to be encoded by ilv5+"]; Mg2+ requirement shown for S. pombe crude enzyme [source: PMID:35325114 "it has been confirmed that at least the reaction using (S)-2-aceto-2-hydroxybutanoate as a substrate requires Mg2+ in S. pombe"].
- Mitochondrial: [source: PMID:35325114 "Like ALS, the protein encoded by ilv5+ is localized in the mitochondria (Matsuyama et al. 2006)."]; UniProt has a transit peptide of undetermined length.
- UniProt catalytic activities cover both acetolactate (Rhea:22068) and acetohydroxybutanoate (Rhea:13493) [UniProt:P78827].
- GOA lacks an isoleucine BP although UniProt pathway lists step 2/4 of isoleucine synthesis and the PomBase GO-CAM places ilv5 part_of GO:1901705 -> proposed NEW GO:1901705 (ilv5 itself catalyses the step).
- GOA ISS "L-leucine metabolic process" (GO:0006551, from S. cerevisiae ILV5) -> MODIFY to GO:0009098. The PomBase GO-CAM leucine-branch ilv5 activity also uses GO:0006551 (module notes flag this).
- generic oxidoreductase activity -> MODIFY to GO:0004455 (as in S. cerevisiae ILV5 review).
- S. cerevisiae Ilv5 moonlights in mtDNA nucleoid stability; no S. pombe data and no such annotation in GOA for ilv5. Not a core function here (differs from the S. cerevisiae review, which has a second core function for dsDNA binding).

## 2026-12-22 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `ilv5-phylo.yaml` (`PANTHER:PTHR21371`, 149 leaves; `ilv5` / `UniProtKB:P78827` at leaf `PTN000483131` in `PTHR21371:SF1`, 7 steps below LUCA speciation node `PTN000483120` across 0 duplications and 1 horizontal-transfer node `PTN004540377` and 3 steps below Dikarya speciation node `PTN001085749` across 0 duplications, path lengths 1.76 / 0.29).
- Added structured `propagation_review` (`NO_FAILURE_CORE`) and verbatim `ilv5-phylo.yaml` + `PTHR21371-review.yaml` quotes on all 3 GOA `IBA` rows:
  - `GO:0004455` (`ketol-acid reductoisomerase activity`, `PTN000483120`, 4 seeds spanning both branches including 1:1 Ascomycota ortholog `SGD:S000004347` `ILV5` at 75% identity over 325 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0005739` (`mitochondrion`, Dikarya node `PTN001085749`, single 1:1 Ascomycota ortholog seed `SGD:S000004347` at 75% identity, corroborated by *S. pombe* YFP localization `PMID:16823372`): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0009099` (`L-valine biosynthetic process`, `PTN000483120`, single bacterial seed `UniProtKB:P05793` *E. coli* `ilvC` at 27% identity over 315 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`; `SOUND` across `SF1` in `PTHR21371-review.yaml`).
