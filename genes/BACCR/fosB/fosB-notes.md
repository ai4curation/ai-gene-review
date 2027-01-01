# fosB (Q81EF2, BC_2027) notes: Bacillus cereus ATCC 14579

## 2026-12-14 Deep research status

Deep research could not be generated for this gene: falcon returned 403 (authentication),
perplexity was out of quota, and the claude-code provider exited 1. No
`-deep-research-<provider>.md` file exists. The literature search below was done by hand
with PubMed (query `FosB Bacillus cereus fosfomycin`, 4 hits: PMID:24004181,
PMID:23030527, PMID:36525630, PMID:39438783), plus the S. aureus FosB mechanism paper
PMID:23256780 already used by `genes/STAAT/fosB`. PMID:39438783 is a Klebsiella
variicola genome/phage paper that only mentions a phage-borne fosB, so it is not used.
No FEBA fitness data exist for this organism.

## Identity of the characterized enzyme (important)

The papers describe "FosB from Bacillus cereus" (FosB-Bc) but do not name the strain.
The crystal structures of PMID:24004181 (PDB 4JH1-4JH9) map in RCSB/SIFTS to
**Q739M9, FosB of B. cereus ATCC 10987 (BCE_2111)**, not to this entry (ATCC 14579).
Q81EF2 has no PDB cross-reference and no publication assays it.

`fosB-bioinformatics/compare_fosb_homolog.py` shows the two are 138 residues each with
122/138 identical positions (88.4%), and every residue PMID:24004181 assigns a role is
conserved: metal ligands His7, His66, Glu115; Tyr39; Asn50
[source: file:BACCR/fosB/fosB-bioinformatics/RESULTS.md "Every residue PMID:24004181 assigns a role in the active site is conserved in Q81EF2"].
So the biochemistry transfers to Q81EF2 by ISS, not as direct evidence.

## What FosB-Bc does (Q739M9 data, transferred)

- Mn2+-dependent thiol transferase opening the fosfomycin epoxide at C1 with
  bacillithiol (BSH) or L-cysteine [source: PMID:24004181 "FosBBc is a Mn2+ dependent thiol transferase like the homologous FosA and FosX enzymes, rather than the Mg2+ dependent thiol transferase originally reported"].
- Metal activation and thiol preference: apparent kcat with BSH is 9.3 s-1 (Mn2+),
  1.3 s-1 (Ni2+), 1.0 s-1 (Mg2+); with L-Cys 2.0, 0.6 and not determinable
  [source: PMID:24004181 "The results demonstrate that FosBBc has a preference for BSH over L-Cys with metal activation in vitro as follows: Mn2+ > Ni2+ > Mg2+. These results indicate that FosBBc is a Mn2+ dependent bacillithiol-S-transferase."].
- Zn2+ inhibits [source: PMID:24004181 "Zn2+ is a potent inhibitor of enzymatic activity for FosBBc"].
- Earlier screen: bacillus FosB enzymes prefer BSH but discriminate little between Ni(II)
  and Mg2+ [source: PMID:23030527 "The enzymes from bacilli also show a substantial preference for BSH but exhibit far less discrimination between the two metals"].
- Homodimer of the VOC superfamily, metal ligands His7, His66, Glu115; product
  structures with L-Cys-fosfomycin (4JH7) and BS-fosfomycin (4JH9) [PMID:24004181].
- Competitively inhibited by phosphonoformate; structure with PPF [PMID:36525630,
  abstract only].
- In S. aureus, FosB is a BSH-S-transferase and BSH loss increases fosfomycin sensitivity
  [PMID:23256780].

## Annotation decisions

| Term | Evidence | Action | Note |
|---|---|---|---|
| GO:0000287 magnesium ion binding | IEA (UniRule) | KEEP_AS_NON_CORE | Mg2+ does activate (weakly); Mn2+ is the best activator. Added NEW GO:0030145 manganese ion binding (ISS from Q739M9). |
| GO:0005737 cytoplasm | IEA | ACCEPT | soluble homodimer, no signal peptide; prokaryote so cytoplasm is informative |
| GO:0016765 transferase activity, transferring alkyl or aryl (other than methyl) groups | IEA | ACCEPT | best existing term; specific term missing (see below) |
| GO:0046677 response to antibiotic | IEA | ACCEPT | antibiotic-inactivation resistance determinant |

Consistent with `genes/STAAT/fosB` (A8Z522): same actions on the four shared rows, and the
same proposed term name, "fosfomycin bacillithiol-S-transferase activity".

## UniProt / Rhea / EC / GO gap (Antimicrobial Resistance project)

- UniProt Q81EF2 gives only `EC=2.5.1.-` (HAMAP MF_01512) and no CATALYTIC ACTIVITY /
  Rhea reaction. The same is true of every reviewed FosB entry, including the
  crystallized Q739M9 (checked by UniProt REST query `fosfomycin AND reviewed:true AND
  ec:*`, 2026-12-14). By contrast FosA (Q9I4K6, PA1129) carries EC 2.5.1.18 and
  RHEA:16437 (generic glutathione transferase reaction).
- ENZYME has no EC number for the fosfomycin thiol transfer (enzyme.dat grep for
  "fosfomycin" returns only biosynthetic enzymes such as HPP epoxidase, EC 1.11.1.23).
- Rhea search "fosfomycin" returns only RHEA:10808 ((S)-2-hydroxypropylphosphonate + H2O2
  = (1R,2S)-epoxypropylphosphonate + 2 H2O; the biosynthetic epoxidase). "bacillithiol"
  returns only RHEA:33427 (a bacillithiol-forming reaction). Rhea therefore has no
  fosfomycin + bacillithiol or fosfomycin + L-cysteine reaction, so neither rhea2go nor
  ec2go can supply a specific GO term.
- GO has no current fosfomycin thiol-transferase term. GO previously had
  GO:0034798 "fosfomycin 2-L-cysteine ligase activity" and GO:0034797 "fosfomycin
  2-glutathione ligase activity" (UM-BBD-derived); both are now obsolete with the comment
  "This term was obsoleted because there is no evidence that this specific reaction
  exists" (go-ontology issue 28261). The obsolete GO:0034798 definition gave the product
  as (1R,2R)-1-L-cysteine-2-hydroxypropylphosphonate; the FosB-Bc product crystallized in
  4JH7 is (1R,2S)-1-(S-L-cysteinyl)-2-hydroxypropylphosphonate, so a new term should
  take its reaction from the structural/NMR work, not revive the old definition.
- What would close the gap: a Rhea reaction bacillithiol + fosfomycin =
  (1R,2S)-1-(S-bacillithiolyl)-2-hydroxypropylphosphonate (and the L-cysteine variant),
  a full EC number (or annotation of the FosB subfamily to a new 2.5.1.x), and a GO MF
  term "fosfomycin bacillithiol-S-transferase activity" under GO:0016765. Until then
  GO:0016765 is the most specific correct MF. GO:0004364 glutathione transferase activity
  is wrong for FosB (Gram-positives lack glutathione).
- CARD ARO:3000172 (FosB) definition says FosB "is dependent on the cofactor Magnesium
  (II)" and cites PMID:24004181, which concludes the enzyme is Mn2+-dependent. Worth
  flagging to CARD (not recorded as a structured source defect because the ARO file is
  an uncommitted cache).

## UniProt text defects

The HAMAP MF_01512 text on Q81EF2 is out of date relative to the FosB-Bc literature:
"L-cysteine is probably the physiological thiol donor" (BSH is preferred in vitro by
every FosB tested, PMID:23030527, PMID:24004181, PMID:23256780), and COFACTOR Mg(2+)
(Mn2+ is the best activator of FosB-Bc). Recorded as source_defects (UNIPROT,
PROBABLE, CHECK) on the UniProt file reference.
