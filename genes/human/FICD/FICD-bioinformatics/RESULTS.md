# FICD (UniProtKB Q9BVA6) feature map, structural interfaces and ortholog conservation

Run date: 2026-12-25 (UTC). All numbers below are read from the files in `results/`,
which the scripts in this folder produced. Positions are in the numbering of the displayed
UniProt sequence (Q9BVA6, 458 aa, sequence version 2, entry version 177).

## What was run

| Step | Script | Output |
|---|---|---|
| Contacts in PDB biological assemblies | `interfaces.py` | `results/dimer_and_bip_interface.yaml` |
| Feature map | `feature_map.py` | `results/FICD-feature-map.yaml`, `.tsv` (one row per residue), `.svg` |
| Ortholog conservation | `conservation.py` | `results/ortholog_conservation.tsv`, `results/ortholog_identity.tsv` |

`just all` regenerates everything (`FICD_BIO_SCRATCH` sets the scratch directory for the
environment and the downloaded mmCIF files; nothing is downloaded into this folder).
`just test-other` runs the first two scripts on HSPA5.

## Provenance

| Source | URL / file | Status on run date |
|---|---|---|
| UniProt flat file | `genes/human/FICD/FICD-uniprot.txt` (entry version 177, 04-NOV-2026) | local file, parsed |
| InterPro API | `https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/Q9BVA6` | 200; InterPro 111.0, Pfam 39.0, PANTHER 19.0, PROSITE profiles 2026_01, CATH-Gene3D 4.3.0, SUPERFAMILY 1.75 |
| PDBe SIFTS, per accession | `https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/Q9BVA6` | **422** (the endpoint rejected a UniProt accession); not used |
| PDBe best structures (SIFTS ranges) | `https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/Q9BVA6` | 200 |
| RCSB data API | `https://data.rcsb.org/rest/v1/core/entry/<ID>`, `.../polymer_entity/<ID>/<n>` | 200 for all 15 entries |
| RCSB coordinates | `https://files.rcsb.org/download/<ID>.cif` | 200 for all 15 entries |
| AlphaFold DB | `https://alphafold.ebi.ac.uk/api/prediction/Q9BVA6` and `AF-Q9BVA6-F1-confidence_v6.json` | 200; model version 6, created 2025-08-01, sequence identical to the flat file |
| UniProt REST | `https://rest.uniprot.org/uniprotkb/<ACC>.fasta` | 200 for the four orthologs |

Software: Python 3, gemmi 0.7.5 (mmCIF parsing, assembly operators), Biopython 1.89
(PairwiseAligner), PyYAML, requests. Every request URL and HTTP status is logged in the
`generated` block of each YAML. `interpro/panther/PTHR13504/` holds no alignment file, so
conservation was done on sequences fetched from UniProt.

## Feature map (compact)

Source: `results/FICD-feature-map.yaml` (notes and evidence tags are kept verbatim there).

| Start | End | Feature | Source |
|---|---|---|---|
| 1 | 23 | Topological domain, cytoplasmic | UniProt TOPO_DOM (ECO:0000305, PubMed:25601083) |
| 24 | 44 | Transmembrane helix, signal-anchor for type II membrane protein | UniProt TRANSMEM (ECO:0000255) |
| 45 | 458 | Topological domain, lumenal | UniProt TOPO_DOM (ECO:0000305, PubMed:25601083) |
| 79, 80, 183 | | O-AMP-serine / O-AMP-threonine / O-AMP-threonine, by autocatalysis | UniProt MOD_RES (ECO:0000305, PubMed:25601083) |
| 92 | 192 | TPR-like helical domain superfamily (IPR011990, G3DSA:1.25.40.10); SSF48452 is 106-180 | InterPro API |
| 106 | 139 | TPR 1 (also IPR019734 / PS50005 at 106-139) | UniProt REPEAT; InterPro API |
| 140 | 173 | TPR 2 | UniProt REPEAT |
| 193 | 445 | Fido-like domain superfamily (IPR036597, G3DSA:1.10.3290.10); SSF140931 is 260-431 | InterPro API |
| 230 | 235 | Inhibitory (S/T)XXXE(G/N) motif, sequence TVAIEG; regex `[ST]...E[GN]` has this single match | UniProt MOTIF (PubMed:22266942); computed |
| 234 | 234 | Glu234: SITE "Important for autoinhibition of adenylyltransferase activity"; BINDING ATP | UniProt SITE, BINDING |
| 275, 446 | | N-linked (GlcNAc...) asparagine | UniProt CARBOHYD (PubMed:25601083) |
| 285 | 420 | Fido domain (IPR003812, PS51459); Pfam PF02661 Fic/DOC family is 285-381 | UniProt DOMAIN; InterPro API |
| 316 | 319 | ATP binding (VGHH) | UniProt BINDING |
| 363 | 371 | Fic catalytic motif HPFx[DE]GN[GK]R, sequence HPFIDGNGR (H363 P364 F365 I366 D367 G368 N369 G370 R371); single match | computed (regex) |
| 363 | 374 | Same motif extended to the second arginine (HPFx[DE]GN[GK]RxxR), sequence HPFIDGNGRTSR; single match | computed (regex) |
| 363 | 363 | Active site His363 | UniProt ACT_SITE (PubMed:22266942) |
| 367 | 374 | ATP binding (DGNGRTSR) | UniProt BINDING |
| 399 | 400 | ATP binding (YY) | UniProt BINDING |
| 407 | 407 | ATP binding (Asn407) | UniProt BINDING |
| 37 | 457 | Family: IPR040198 Fido domain-containing protein / PTHR13504 | InterPro API |

UniProt MUTAGEN lines (verbatim notes): 76..77 "TS->AA: Does not affect auto-AMPylation.";
79..80 "ST->AA: Decreased AMPylation."; 168 "T->A: Does not affect level of auto-AMPylation.";
170 "S->A: Does not affect level of auto-AMPylation."; 172 "Y->F: Does not affect level of
auto-AMPylation."; 183 "T->A: Decreased AMPylation."; 234 "E->G: Promotes adenylyltransferase
activity."; 258 "L->D: Abolishes homodimerization."; 275 "N->Q: Strongly decreased
N-glycosylation. Abolished N-glycosylation; when associated with Q-446."; 363 "H->A: Abolishes
adenylyltransferase activity."; 446 "N->Q: Slightly decreased N-glycosylation. Abolished
N-glycosylation; when associated with Q-275."

UniProt lists one VARIANT line: 374, "R -> H (in SPG92; uncertain significance; decreased
de-AMPylation activity resulting in significantly increased levels of AMPylated HSPA5/BiP in
patient cells; dbSNP:rs200289202)", VAR_089958, ECO:0000269|PubMed:36136088.

Note on the catalytic motif: the nine-residue pattern given for this analysis ends at
Arg371. Arg374 lies three residues after it, inside the UniProt ATP-binding range 367-374
and inside the 12-residue extended pattern.

## Experimental structure coverage

15 PDB entries, all X-ray, all covering only the lumenal TPR + Fido region. The union of the
SIFTS-mapped ranges is 102-445 (344 residues inside, 114 outside). Residues actually modelled
(CA present, from the coordinates): union 102-442; modelled in every entry: 108-208 and
214-433. Nothing N-terminal of residue 102 (cytoplasmic tail, transmembrane segment, lumenal
linker 45-101) and nothing C-terminal of 442 has experimental coordinates.

| PDB | Res. (Å) | Chains (mapped range) | Title (RCSB) | Sequence differences seen in coordinates | Assembly 1 |
|---|---|---|---|---|---|
| 4U04 | 2.48 | A/B 102-445 | Structure of a eukaryotic fic domain containing protein | none | FICD homodimer |
| 4U07 | 2.64 | A/B 102-445 | ATP bound to eukaryotic FIC domain containing protein | none | FICD homodimer |
| 4U0S | 2.49 | A/B 102-445 | Structure of Eukaryotic fic domain containing protein with ADP | E234G | FICD homodimer |
| 4U0U | 2.98 | A/B 102-445 | Wild type eukaryotic fic domain containing protein with ADP | none | FICD homodimer |
| 4U0Z | 2.95 | A-H 102-445 | Eukaryotic Fic Domain containing protein with bound APCPP | none | FICD homodimer (7 dimeric assemblies listed) |
| 6I7G | 2.70 | A/B 104-445 | Crystal structure of dimeric wild type FICD complexed with ATP | none (Ser at 103) | FICD homodimer |
| 6I7H | 2.25 | A 104-445 | Crystal structure of dimeric FICD mutant K256S | K256S | FICD homodimer (symmetry mate) |
| 6I7I | 2.33 | A 104-445 | Crystal structure of dimeric FICD mutant K256A complexed with MgATP | K256A (Ser at 103) | FICD homodimer (symmetry mate) |
| 6I7J | 2.65 | A 104-445 | Crystal structure of monomeric FICD mutant L258D | L258D (Ser at 103) | monomer |
| 6I7K | 2.54 | A 104-445 | Crystal structure of monomeric FICD mutant L258D complexed with MgATP | L258D (Ser at 103) | monomer |
| 6I7L | 2.32 | A 104-445 | Crystal structure of monomeric FICD mutant L258D complexed with MgAMP-PNP | L258D (Ser at 103) | monomer |
| 6ZMD | 2.64 | B 102-445 | Crystal structure of HYPE covalently tethered to BiP bound to AMP-PNP | T168A, T183A, E234G, L258D, E404C | FICD + human BiP (P11021) |
| 7B7Z | 1.70 | A 104-445 | DeAMPylation complex of monomeric FICD and AMPylated BiP (state 1) | L258D, H363A (Ser at 103) | FICD + Chinese hamster BiP (G3I8R9) |
| 7B80 | 1.87 | A 104-445 | DeAMPylation complex of monomeric FICD and AMPylated BiP (state 2) | L258D, H363A (Ser at 103) | FICD + Chinese hamster BiP (G3I8R9) |
| 9YZ5 | 2.58 | A/B 105-433 | human FicD bound with farnesyl pyrophosphate | E234G | FICD homodimer (symmetry mate) |

Three entries are complexes with BiP: 6ZMD, 7B7Z and 7B80 (partner named from the mmCIF
`_entity.pdbx_description` "Endoplasmic reticulum chaperone BiP" and `_struct_ref`). The RCSB
`pdbx_mutation` field for the FICD entity of 7B80 is empty, but its coordinates carry Asp at
258 and Ala at 363, as in 7B7Z. In every entry the author residue numbers match the UniProt
sequence at ≥98.5% of modelled residues, so author numbering is UniProt numbering here.

## AlphaFold coverage

AF-Q9BVA6-F1, model version 6, residues 1-458, global mean pLDDT 83.56; fractions: very high
0.703, confident 0.083, low 0.063, very low 0.151.

| Segment | Residues | Mean pLDDT | Min pLDDT |
|---|---|---|---|
| Cytoplasmic tail | 1-23 | 46.3 | 29.11 |
| Transmembrane signal-anchor | 24-44 | 76.3 | 56.5 |
| Lumenal linker, no PDB coverage | 45-101 | 42.3 | 20.89 |
| Start of crystallised construct | 102-105 | 94.7 | 92.56 |
| TPR 1 | 106-139 | 96.2 | 91.81 |
| TPR 2 | 140-173 | 95.4 | 91.75 |
| Between TPR 2 and Fido (includes inhibitory motif 230-235, mean 96.0) | 174-284 | 95.8 | 80.75 |
| Fido domain (catalytic motif 363-371 mean 97.2; 363-374 mean 97.5) | 285-420 | 96.3 | 82.19 |
| After Fido, inside PDB mapped range | 421-445 | 78.9 | 43.69 |
| C-terminal tail, no PDB coverage | 446-458 | 46.4 | 41.0 |

Residues inside the PDB mapped-range union have mean pLDDT 94.7; residues outside it 49.9.

## Interfaces (4.0 Å, non-hydrogen atoms, biological assembly 1)

Source: `results/dimer_and_bip_interface.yaml`.

**FICD–FICD dimer interface.** Nine entries have a FICD homodimer as assembly 1 (4U04, 4U07,
4U0S, 4U0U, 4U0Z, 6I7G, 6I7H, 6I7I, 9YZ5).

- In all nine: Arg250, Tyr251, Ala252, Lys256, Ser257, Leu258, Gln261, Asn262, Arg296,
  Gly299, Tyr300, Val301, Pro303, Val304.
- In some (entries out of nine): Ile246 (8), Val253 (8), Gly255 (8), Ile265 (8), Arg295 (7),
  Pro254 (6), Arg308 (2), Glu292 (1), Ala306 (1).

Lys256, Leu258 and Gly299 are therefore all at the computed dimer interface in every dimeric
entry (in 6I7H and 6I7I position 256 is the engineered Ser/Ala and is still in contact).
The three L258D entries without BiP (6I7J, 6I7K, 6I7L) have a monomeric assembly 1.
The dimer interface lies in the segment between TPR 2 and the Fido domain and the first
part of the Fido domain; it does not include the catalytic motif.

**FICD–BiP interface.** Three entries (6ZMD with human BiP; 7B7Z and 7B80 with hamster BiP).
All three FICD chains carry L258D, and 6ZMD is a covalently tethered (E404C) complex.

- In all three: Leu104, Glu105, Ala108, Ala109, Asn111, Gln112, Met116, Lys121, Lys124,
  Lys127, Leu128, His131, Lys134, Met135 (TPR 1 and its N-terminal flank); Leu315, Val316,
  Gly317, His318, Arg396, Tyr400 (Fido domain).
- Additional in 7B7Z and/or 7B80: Ile233 (7B7Z only), Glu234, Gly235, Thr237, Ser257, Glu259,
  Glu260, Gln313, Val314, Ile366, Glu404; Asn369 (7B80 only).
- BiP residues in contact (author numbering) include Thr518 and its neighbours 514-523 and
  residues of the nucleotide-binding domain and linker (197, 217, 236-243, 404-417, 442-450,
  491-496); full lists are in the YAML.

Arg371 and Arg374 are in neither the dimer interface nor the BiP protein interface at 4 Å.

**Nucleotide contacts.** Residues within 4 Å of bound nucleotide in the entries that have one:

- ATP (4U07, 6I7G, 6I7I, 6I7K): Thr230, Ile233, Glu234, Val316, His319, His356, Val360,
  His363, Asp367, Gly368, Asn369, Gly370, Arg371, Arg374, Tyr399, Tyr400, Leu403, Glu404, Asn407.
- AMP on BiP in the deAMPylation complexes (7B7Z, 7B80; FICD carries H363A): Glu234, Val316,
  His319, His356, Val360, Asp367, Gly368, Asn369, Gly370, Arg374, Tyr399, Tyr400, Leu403,
  Glu404, Asn407. Arg371 is not within 4 Å of AMP in these two entries.
- Mg2+ (11 entries): Glu234, Glu242, Lys256, Asp367, Arg371 (union).

Contacts with crystallisation additives (PEG species, sulfate, ethanol, tartrate) are listed
in the YAML and should not be read as functional sites.

## Ortholog conservation

Global pairwise alignments to Q9BVA6 (BLOSUM62, gap open -10, extend -0.5):

| Ortholog | Length | Identity over aligned columns |
|---|---|---|
| Q8BIX9 FICD_MOUSE | 458 | 89.5% (410/458) |
| A0A061I403 FICD_CRIGR | 455 | 90.5% (412/455) |
| Q8SWV6 FICD_DROME | 492 | 49.3% (218/442) |
| Q23544 FICD_CAEEL | 508 | 41.1% (181/440) |

From `results/ortholog_conservation.tsv` (80 positions):

- Catalytic motif 363-371: identical in all four except Ile366 (Val in fly, Thr in worm),
  which is the "x" position of the pattern. His363, Asp367, Gly368, Asn369, Gly370, Arg371
  are identical in all four. Thr372 identical in all; Ser373 is Ala in worm; Arg374
  identical in all four.
- Inhibitory motif 230-235: Glu234, Val231, Ile233, Gly235 identical in all four; Thr230 is
  Ser in fly and Ala232 is Gly in fly (both allowed by the (S/T)XXXE(G/N) pattern).
- Dimer interface: Lys256, Gly299, Gly255, Ser257, Asn262, Ile246, Glu292, Arg295, Arg296,
  Pro303 identical in all four. Leu258 is Leu in mouse and hamster and Ile in fly and worm.
  Tyr251 (Met in fly and worm), Gln261 (His in fly and worm) and Tyr300 (His in fly, Asn in
  worm) differ outside mammals.
- Other: glycosylation sites Asn275 and Asn446 and AMPylation site Thr183 are identical in
  all four; Ser79 is Cys in mouse; Thr80 is Lys in fly.

## Variant placement lookup

Read from the rows of `results/FICD-feature-map.tsv`.

| Position | Residue | Topology | Domain | Motif | UniProt sites | UniProt variant line | In PDB (entries modelled) | pLDDT | Interface / ligand contacts | Orthologs |
|---|---|---|---|---|---|---|---|---|---|---|
| 371 | Arg | Lumenal | Fido (285-420) | last residue of HPFx[DE]GN[GK]R (363-371) | BINDING: ATP (367-374) | none at this position | yes (15 of 15) | 97.8 | no dimer or BiP contact; within 4 Å of ADP, AMP-PNP, AMP-PCP, ATP, FPP, Mg2+, phosphate, tartrate in the liganded entries; not within 4 Å of AMP in 7B7Z/7B80 | Arg in all four |
| 374 | Arg | Lumenal | Fido (285-420) | three residues after the 9-residue motif; last residue of the extended HPFx[DE]GN[GK]RxxR (363-374) | BINDING: ATP (367-374) | R -> H (in SPG92; uncertain significance; ...), VAR_089958, PubMed:36136088 | yes (15 of 15) | 98.4 | no dimer or BiP contact; within 4 Å of ADP, AMP, AMP-PNP, AMP-PCP, ATP | Arg in all four |

UniProt has no VARIANT line for position 371 (or for any position other than 374), so a
variant such as Arg371Ser is placed here by position only; this analysis says nothing about
its pathogenicity or its effect on activity. Any other position can be looked up as one row
of the TSV (columns: topology, domain/repeat, motif, sites, mutagenesis, variants, secondary
structure, signatures, PDB coverage, pLDDT, residue modelled count, dimer-interface count,
ligand contacts, BiP-interface count).

## Limitations

- The per-accession PDBe SIFTS endpoint returned 422; PDB ranges come from PDBe
  `best_structures` (they agree with the UniProt `DR PDB` lines for all 15 entries).
- `in_pdb_mapped_range` and `n_pdb_entries` in the TSV are mapped construct ranges; use
  `n_pdb_entries_residue_modelled` for residues that have coordinates.
- Contacts are a plain 4.0 Å heavy-atom distance cut on assembly 1 as deposited (all
  alternate conformations, first model). No energetics, no buried-surface calculation, and
  no check that an assembly is the physiological one beyond the depositor's annotation.
- The BiP complexes use engineered FICD (L258D monomer; H363A in 7B7Z/7B80; E234G and a
  covalent E404C tether in 6ZMD) and BiP from hamster in two of three. Interface residues
  near the active site may differ for wild-type dimeric FICD.
- Ligand contact lists mix substrates with crystallisation additives; only the nucleotide and
  Mg2+ lists are summarised above.
- The cytoplasmic tail, transmembrane segment, lumenal linker (45-101) and C-terminal tail
  (446-458, which contains glycosylation site Asn446) have no experimental coordinates and
  low AlphaFold confidence; the topology there rests on the UniProt annotation alone.
- Conservation is from four pairwise alignments, not a family alignment or a tree, and the
  N-terminal region aligns poorly to the fly and worm proteins, so positions before ~100
  (Thr76-Thr80) are not reliable there.
- The SVG is a schematic and is not meant for measurement.
- `genes/human/FICD/FICD-phylo.yaml` was not used by these scripts.

## Checklist

- [x] Scripts use no hardcoded inputs or outputs: flat file, output paths, motifs, ortholog
  accessions, PDB subset and cutoff are arguments; the FICD-specific values live only in the
  `justfile` defaults.
- [x] Tested on another input: `just test-other` ran `feature_map.py` on
  `genes/human/HSPA5/HSPA5-uniprot.txt` (P11021, 654 aa: 105 UniProt features, 36 InterPro
  signature locations, 33 PDB entries, pLDDT for 654 residues) and `interfaces.py` on HSPA5
  with 6ZMD, where it named FICD as the hetero partner. Test output was written outside the
  repository and not kept. `conservation.py` was not run on a second gene.
- [x] Analyses completed as expected (exit status 0; one non-200 request, the SIFTS endpoint
  noted above).
- [x] Direct results of the scripts are in `results/`.
- [x] Summary includes provenance (URLs, HTTP status, database versions, dates).
- [x] No results are hardcoded; conclusions are only in this file.
- [x] Downloaded mmCIF files, the AlphaFold confidence JSON and the Python environment were
  kept outside the repository and removed.
- [ ] Physiological relevance of each deposited assembly was not independently verified.
- [ ] Independent second method for the interfaces (e.g. PISA) was not run.
