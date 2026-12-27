# LTBP4 (Q8N2S1) feature map

Built by `feature_map.py build` (see `justfile`); every number below is read
from the generated `feature_map.yaml`, which is the authoritative output. All
positions are in the canonical UniProt numbering (Q8N2S1-1, 1624 residues)
unless stated. Inputs: the committed `../LTBP4-uniprot.txt` (entry version 191,
sequence version 2), UniProt REST (isoform sequences, LTBP1 Q14766), NCBI
efetch (RefSeq proteins), Ensembl REST (MANE Select), AlphaFold DB and PDBe.
`literature_regions.yaml` is the only hand-curated input.

## 1. Three numbering systems are in use

| Scheme | UniProt isoform | RefSeq | Length | To canonical |
|---|---|---|---|---|
| canonical | Q8N2S1-1 (LTBP-4L) | NP_001036009.1 / NM_001042544 | 1624 | identity |
| mane | Q8N2S1-2 (LTBP-4S) | NP_001036010.1 / NM_001042545 | 1557 | +67 for MANE residues 85-1557 (canonical 152-1624); MANE 1-84 are isoform-specific |
| legacy | Q8N2S1-3 | NP_003564.2 / NM_003573 | 1587 | +37 for legacy residues 32-1587 (canonical 69-1624); legacy 1-31 are isoform-specific |

- The isoforms rebuilt from the `VAR_SEQ` features equal the isoform sequences
  UniProt serves (all four). NP_001036009.1 and NP_001036010.1 are identical
  to Q8N2S1-1 and Q8N2S1-2; NP_003564.2 differs from Q8N2S1-3 by one residue
  (V11A, inside the isoform-specific N-terminus).
- Ensembl reports MANE Select as ENST00000396819 = NM_001042545.2, a
  1557-residue protein, so MANE Select is the short isoform and is **not** the
  UniProt canonical sequence.
- The ARCL1C literature names variants in the legacy numbering. Checked against
  the sequences: legacy C274 = canonical C311 (TB1, disulfide 289-311; UniProt
  VAR_064153), legacy C1186 = canonical C1223 (TB3, disulfide 1207-1223),
  legacy C1286 = canonical C1323 (EGF-like 14, disulfide 1323-1336), legacy
  R1377 = canonical R1414 (linker after TB4, no domain feature).
- `uv run python feature_map.py residue {canonical|mane|legacy} N` converts a
  single position and lists the UniProt features at it.

## 2. Topology

- Signal peptide 1-27 (UniProt, predicted). No transmembrane feature in
  UniProt. A 19-residue Kyte-Doolittle screen (threshold 1.6) finds one
  hydrophobic window, 10-31, which is the signal peptide, and none in the
  mature chain. LTBP4 is a secreted protein with no membrane-spanning segment.
- LTBP-4S (MANE) and the legacy isoform have different N-termini; the screen
  was run on the canonical sequence only.

## 3. Domain map (canonical numbering; AlphaFold mean pLDDT in brackets)

| Region | Residues | pLDDT | Note |
|---|---|---|---|
| Signal peptide | 1-27 | 37.7 | |
| Disordered, basic | 125-146 | 31.0 | upstream of first EGF |
| EGF-like 1 (4-Cys) | 149-181 | 49.2 | LTBP-4L-specific up to residue 151 |
| TB 1 (hybrid-like) | 287-339 | 68.9 | ARCL1C C311G |
| EGF-like 2, calcium-binding | 357-397 | 75.0 | |
| TB 2 | 407-459 | 81.3 | N-glycan N425 |
| Disordered, proline-rich hinge | 474-546 | 34.5 | protease-sensitive hinge construct 483-565 (PMID:25338755) |
| EGF-like 3 | 545-586 | 74.5 | no calcium-binding consensus |
| EGF-like 4-8, calcium-binding | 587-793 | 74-77 | |
| EGF-like 9-11, calcium-binding | 834-960 | 71-75 | |
| EGF-like 12, calcium-binding | 1049-1090 | 78.1 | |
| Disordered, proline-rich | 1130-1179 | 38.7 | DMD-modifier T1141M lies here |
| TB 3 (LAP-binding 8-Cys) | 1181-1235 | 84.5 | see section 4 |
| EGF-like 13-14, calcium-binding | 1253-1337 | 83.4, 76.3 | ARCL1C C1323S in EGF-like 14 |
| TB 4 | 1349-1402 | 79.4 | |
| Disordered, proline-rich | 1446-1524 | 34.7 | |
| EGF-like 15, 16 | 1533-1618 | 74.1, 79.5 | EGF-like 16 matches the calcium-binding pattern |

- The PROSITE calcium-binding EGF pattern (PS01187) matches 17 times and the
  Asx-hydroxylation pattern (PS00010) 14 times. The
  per-domain consensus calcium-ligand residues and candidate hydroxylated
  Asn are listed under each `DOMAIN` feature in `feature_map.yaml`.
- Predicted N-glycosylation sequons: N352, N425, N1055, N1200, N1339 (same
  five as UniProt). LTBP-4S has one extra sequon in its isoform-specific
  N-terminus (MANE N62), with no canonical equivalent.
- No RGD motif in any of the four UniProt isoforms. UniProt lists no active
  site, binding site or site features: LTBP4 is not an enzyme.

## 4. TB3, the latent TGF-beta binding domain, compared with LTBP1

Aligned without gaps to LTBP1 TB3 (Q14766 1347-1401):

```
LTBP4 1181 RECYFDTAAPDACDNILARNVTWQECCCTVGEGWGSGCRIQQCPGTETAEYQSLC 1235
LTBP1 1347 KECYYNLNDASLCDNVLAPNVTKQECCCTSGVGWGDNCEIFPCPVLGTAEFTEMC 1401
```

- The two LTBP1 cysteines that form the interchain disulfides with Cys33 of
  the TGF-beta1 propeptide (1359, 1384) align with LTBP4 C1193 and C1218, the
  residues UniProt annotates by similarity.
- LTBP1 acidic residues that are not acidic in LTBP4: D1355 -> A1189,
  D1382 -> S1216, E1385 -> R1219, E1399 -> S1233. The first three are an
  alanine, a serine and an arginine, as in the published description of the
  LTBP-4 substitutions that weaken propeptide binding (PMID:15567420); the
  paper's residue list was read from the abstract only, so the match is by
  residue type, not by stated position.
- The LTBP1 FP dipeptide (1387-1388) following the second exchange cysteine
  is QQ (1221-1222) in LTBP4, again as described in PMID:15567420.
- ARCL1C C1223 (legacy C1186) is the cysteine immediately after that QQ
  dipeptide; UniProt pairs it with C1207.

This is a sequence comparison. It locates the residues the binding studies
describe; it does not measure binding.

## 5. Structure coverage

- Experimental structures: none. The UniProt entry has no PDB cross-reference
  and PDBe `best_structures` returns no mapping for Q8N2S1.
- AlphaFold DB AF-Q8N2S1-F1 (model version 6) covers all 1624 residues and
  matches the canonical sequence. Mean pLDDT 62.5; 51% of residues are at
  pLDDT >= 70 and 32% below 50. Individual EGF and TB domains are modelled
  with moderate to good confidence (69-85); the four linker regions and the
  N-terminal 150 residues are low confidence. The model says nothing reliable
  about how the domains are arranged relative to one another; the only
  experimental shape information is solution scattering and
  ultracentrifugation of the N- and C-terminal regions (PMID:34539739) and
  the compact-to-extended switch seen for LTBP-4L (PMID:31548410).

## 6. Literature-mapped regions (from `literature_regions.yaml`)

| Region | Reported | Canonical | Partners |
|---|---|---|---|
| N-terminal construct | MANE 29-394 | 152-461 plus 56 LTBP-4S-specific residues | fibulin-4, heparan sulfate; not tropoelastin (PMID:34539739) |
| C-terminal construct | MANE 1114-1557 | 1181-1624 (TB3 to C-terminus) | fibrillin-1 N-terminal fragment, tropoelastin (PMID:34539739) |
| Proline-rich hinge | canonical 483-565 | 483-565 | protease-sensitive (PMID:25338755) |

The numbering of the two PMID:34539739 constructs is inferred (see the
`numbering_note` in the input file). Binding sites for fibulin-5, fibronectin
and heparin are described in the literature only as "N-terminal region"
without coordinates in the text available here, and the fibrillin-1 site as
"C-terminal"; they are not given coordinates in this map.

## Limitations

- Domain boundaries, disulfide pairings and glycosylation sites are UniProt
  rule-based predictions (PROSITE-ProRule), not experimental assignments.
- No interface residues are known at residue resolution for any LTBP4
  partner, so the map places partners on regions, not residues.
- The hydropathy screen is not a topology predictor; it is consistent with,
  but does not prove, the absence of a transmembrane segment.
