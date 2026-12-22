# Mouse Atp5mk (`UniProtKB:Q78IK2`) Curation Notes

## Identity and Orthology
- **UniProtKB**: `Q78IK2` (`ATPMK_MOUSE`, 58 aa, sequence version 1; `MGI:1891435`, gene symbol `Atp5mk`, synonyms `Atp5md`, `Dapit`, `Usmg5`, chromosome 19).
- **PANTHER 19.0**: Leaf `PTN002145726` in `PANTHER:PTHR34038:SF1`, one-to-one murine ortholog of human `ATP5MK` (`Q96IX5`, 91.4% sequence identity across 58 aa) and rat `Atp5mk` (`Q9JJW3`, 98.3% identity, differing only at Ala4 vs Pro4).
- Retains every family-defining structural motif: SIRT3-regulated matrix-proximal `Lys16`/`Lys17` (`PMID:23576753`), `Phe19`-`Asn20`, juxtamembrane `Gly26-Arg27` N-cap, `Ala33-Thr34-Tyr35-Gly36` Fo transmembrane entry motif, central hydrophobic `Leu41` (`KD18 = 1.822` over residues 30–47), aromatic `Tyr44-Phe45` exit, and IMS basic stop-transfer residues `Lys46`, `Arg48`, `Lys50`, `Lys51`.

## Literature Search for Mouse `Atp5mk` (`ND` Policy Verification)
- Targeted PubMed queries executed for `("Atp5mk" OR "Atp5md" OR "Usmg5" OR "Dapit" OR "66477") AND ("mouse" OR "Mus musculus" OR "murine")`:
  - **Subcellular & PTM proteomics**: Da Cruz et al. 2003 (`PMID:12865426`) purified mouse liver mitochondrial inner membranes by organic-acid extraction and 2D-LC-MS/MS (`HDA` for `GO:0005743`). Mootha et al. 2003 (`PMID:14651853`) and Pagliarini et al. 2008 MitoCarta (`PMID:18614015`) identified mouse Atp5mk across mouse tissue mitochondria (`HDA`/`IDA` for `GO:0005739`). Rardin et al. 2013 (`PMID:23576753`) quantified reversible lysine acetylation at `Lys16` and `Lys17` of mouse liver Atp5mk in `Sirt3-/-` vs wild-type mitochondria.
  - **mRNA / tissue expression**: Kontro et al. 2012 (`PMID:22688299`) examined tissue histology in rodent/human samples, and Leguina-Ruzzi et al. 2020 (`PMID:32664368`) measured `Dapit` mRNA induction (>5-fold) in pancreatic islets isolated from glucose-infused mice (whereas all `Dapit` RNAi ATP-synthesis and respirometry assays in `PMID:32664368` were performed in rat `INS-1E` insulinoma cells, not mouse cells).
  - **Negative search result for mouse-specific MF and BP**: No published experimental study in *Mus musculus* directly assays molecular function or biological process via `Atp5mk` knockout, knockdown, reconstitution, or purified mouse Complex V subunit activity. Therefore, MGI's two `ND` annotations (`GO:0003674` molecular_function and `GO:0008150` biological_process, `GO_REF:0000015`) follow the GO evidence-code guideline and are **accepted** (`action: ACCEPT`, `nd_case: INFERABLE`), while core Complex V structural and ATP-synthesis functions are robustly inferred from characterized human (`PMID:21345788`, `PMID:29917077`), bovine (`PMID:17570365`, `PMID:32900941`), and rat (`PMID:17575325`, `PMID:32664368`) orthologs.

## Review of 16 Existing GOA Annotations
- `GO:0045259` (`proton-transporting ATP synthase complex`, 5 rows: `IBA`, `IEA`, `ISO` x2, `ISS`): `ACCEPT`.
- `GO:0005743` (`mitochondrial inner membrane`, `HDA` `PMID:12865426`): `ACCEPT`.
- `GO:0005739` (`mitochondrion`, 5 rows: `IEA`, `ISO`, `HDA` x2, `IDA`): `ACCEPT` per Root Organelle Policy.
- `GO:0031966` (`mitochondrial membrane`, 3 rows: `IEA`, `ISO`, `ISS`): `TOO_GENERAL` (subsumed by mouse `HDA` `GO:0005743` `mitochondrial inner membrane`).
- `GO:0003674` (`ND`) and `GO:0008150` (`ND`): `ACCEPT` (`nd_case: INFERABLE`; note that MGI will need to retire both `ND` rows once the proposed `ISS` rows for `GO:0005198`, `contributes_to` `GO:0046933`, and `GO:0042776` are instantiated).
- `NEW` `ISS` (`GO_REF:0000024` from `UniProtKB:Q96IX5`): `GO:0005198` (`structural molecule activity`, `enables`), `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`, `contributes_to`), and `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`).
- UniProt `CC:FUNCTION` typo noted: `Atp5mk-uniprot.txt` line 56 carries the Swiss-Prot boilerplate typographical error `"and a membrane F(1) domain - the membrane proton channel"` for `F(0)`, recorded as `WRONG_STATEMENT` in `reference_review.source_defects`.
