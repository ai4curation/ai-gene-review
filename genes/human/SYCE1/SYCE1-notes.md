# SYCE1 (human, UniProtKB:Q8N0S2) review notes

Journal for the de novo review of human SYCE1. Quoted text is verbatim from the cached
publication or from `SYCE1-uniprot.txt`.

## 2026-12-05 Sources read

- UniProt record `SYCE1-uniprot.txt` (351 aa, three splice isoforms; SYCE family; Pfam
  PF15233; PANTHER PTHR21731:SF0). Function, subunit and location are "By similarity" to
  mouse Q9D495; the two disease notes are experimental.
- Publications cited by GOA: PMID:15944401 (abstract-only), PMID:27142324 (review,
  abstract-only) and eight proteome-scale interaction screens (PMID:25416956,
  PMID:25910212, PMID:26871637, PMID:27107012, PMID:31515488, PMID:32296183,
  PMID:33961781, PMID:36217029).
- Additional literature fetched: PMID:19247432, PMID:30607510, PMID:32917591,
  PMID:36635604, PMID:25394919, PMID:17339376, PMID:21637789, PMID:27796301,
  PMID:31023827 (full text); PMID:25062452, PMID:25899990, PMID:31916078, PMID:32402064,
  PMID:39909494 (abstracts only).
- `SYCE1-phylo.yaml` (`just phylo human SYCE1`).

## What the protein is

SYCE1 is a coiled-coil protein of the central element of the synaptonemal complex (SC),
the midline structure in which the N-terminal ends of the SYCP1 transverse filaments from
the two homologs meet.

- Discovery and location (mouse): [source: PMID:15944401 "found two proteins localising solely to the central element of the mammalian synaptonemal complex. These new proteins, SYCE1 and CESC1, interact with the transverse filament protein SYCP1, and their localisation to the central element appears to depend on recruitment by SYCP1."] and [source: PMID:15944401 "This suggests a role for SYCE1 and CESC1 in synaptonemal-complex assembly, and perhaps also stability and recombination."]
- Loss of function (mouse): [source: PMID:19247432 "Syce1−/− mice are infertile."];
  [source: PMID:19247432 "In Syce1−/− cells, although AEs are formed and aligned SCs do not assemble between them as indicated by the absence of continuous SYCP1 staining (Figure 2B,D)."]; [source: PMID:19247432 "Syce1−/− oocytes display very similar defects in chromosome synapsis to males (Figure 2G–H)."] So axial elements form and homologs align without
  SYCE1; what fails is construction of the SC between them.
- Structure (human protein): [source: PMID:30607510 "The structural core of SYCE1 is formed by amino acids 25-179, within the N-terminal half of the protein, which mediates SYCE1 dimerization."] and [source: PMID:30607510 "The SYCE1 structure is compatible with it functioning as a physical strut that tethers other components to achieve structural stability of the SC central element."]
- Partner SIX6OS1 (C14orf39): [source: PMID:27796301 "Yeast two-hybrid analysis reveals that SIX6OS1 interacts with SYCE1."]; [source: PMID:32917591 "The N terminus of SIX6OS1 binds and disrupts SYCE1's core dimeric structure to form a 1:1 complex, while their downstream sequences provide a distinct second interface."]; [source: PMID:32917591 "We conclude that both SYCE1-SIX6OS1 binding interfaces are essential for SC assembly, thus explaining how SYCE1's reported clinical mutations give rise to human infertility."]
- Partner SYCE3: [source: PMID:25394919 "Furthermore, we demonstrate that the SYCE3 N-helix interacts with the SYCE1 C-helix, which is another central element component."];
  [source: PMID:36635604 "SYCE3 also interacts with CE complexes SYCE1-SIX6OS1 and SYCE2-TEX12, providing a mechanism for their recruitment."]
- Place in the assembly order: [source: PMID:32917591 "In this capacity, CE proteins have been categorized as synaptic initiation factors (SYCE3, SYCE1, and SIX6OS1) and elongation factors (SYCE2 and TEX12), of which their disruption leads to complete loss of tripartite SC structure and failure of extension of short SC-like stretches, respectively (10, 11, 16–18)."]; [source: PMID:17339376 "We show that SC formation can initiate at sites of SYCE1/SYCP1 localization but that these points of initiation cannot be extended in the absence of SYCE2."]

## Human disease and variant numbering

- Primary ovarian insufficiency (POF12): [source: PMID:25062452 "A nonsense homozygous mutation (c.613C>T) was identified in the SYCE1 gene in both affected sisters."] The parents and
  three brothers were heterozygous; no homozygous male was in the family.
- Non-obstructive azoospermia (SPGF15): [source: PMID:25899990 "The two patients were homozygous for a splice site mutation in SYCE1 which resulted in retention of intron three in the cDNA and premature stop codon."] and [source: PMID:25899990 "Immunostaining of patient's testicular tissue with anti-Syce1 antibody revealed an undetectable level of Syce1."];
  a second family: [source: PMID:31916078 "A novel splice site mutation c.375-2A > G in SYCE1 that is thought to be the cause of azoospermia was identified."]
- Both mouse knockout sexes are infertile, so POF12 and SPGF15 are the same recessive
  loss of function seen in women and in men, not two mechanisms.
- **Numbering.** c.613C>T is numbered on the shorter transcript (UniProt isoform 2, which
  lacks residues 1-36). On the displayed 351-residue sequence the same change is
  c.721C>T, p.Gln241*: [source: PMID:32402064 "SYCE1 c.721C>T (former c.613C>T)"] and
  [source: PMID:32917591 "The POF mutation c.613C>T generates a premature stop codon (p.Gln241*) to give a truncated product of amino acids 1 to 240, relative to the canonical 351–amino acid isoform (Fig. 1B) (41)."] Checked against the UniProt sequence:
  residue 241 of Q8N0S2 is Gln, residue 205 is Thr.
- **Two mouse models of the same human allele disagree on mechanism.** One finds the
  truncated protein: [source: PMID:32917591 "Analysis of SYCE1 expression in the testis of Syce1POF/POF mice confirmed the presence of Syce1 transcript and a protein product of the correct molecular weight, albeit at reduced levels in comparison with WT"]. The
  other does not: [source: PMID:32402064 "No SYCE1 protein was detected in homozygous mutants and Syce1 transcript level was highly diminished, suggesting transcript degradation as the basis of the infertility mechanism."] Either way the outcome is failed synapsis, but
  "truncated SYCE1 that has lost its second SIX6OS1 interface" and "no SYCE1 because the
  transcript is degraded" are different statements of the disease mechanism. The
  c.197-2A>G allele modelled in mouse also gave no detectable protein
  [source: PMID:39909494 "SYCE1 protein was not detected and Syce1 transcript presented minimal levels, suggesting transcript degradation underlying the infertility mechanism."]

## Annotation decisions

- **GO:0005515 protein binding (62 IPI rows).** Every row comes from a proteome-scale
  screen (binary yeast two-hybrid maps and their variant or isoform derivatives, BioPlex,
  the SARS-CoV-2 contactome). The partners are read from the UniProt INTERACTION block;
  none is a synaptonemal complex protein, and SYCE1 is a meiosis-specific protein whose
  somatic expression is ectopic (it is a cancer/testis antigen). All 62 are `REMOVE`
  under the protein-binding policy, with one rule and one reason, so the treatment is
  uniform. The informative partners (SYCP1, SYCE3, SIX6OS1) are not in GOA; they are
  recorded in `core_functions`.
- **GO:0007129 homologous chromosome pairing at meiosis (NAS).** Axial elements align
  without SYCE1; SYCE1 is needed for the SC to form between them. `MODIFY` to
  GO:0007130 synaptonemal complex assembly, which the gene already carries.
- **GO:0070193 synaptonemal complex organization (IEA, InterPro IPR026676).** The same
  signature also maps to its child GO:0007130, so `MODIFY` to that term.
- **Recombination rows.** GO:0007131 `KEEP_AS_NON_CORE`; GO:0035825 `MODIFY` to
  GO:0007131, as for SYCP2 and SYCP3.
- **Molecular function.** No GO term fits; the structural role is given as
  `proposed_molecular_function: structural constituent of synaptonemal complex`, the same
  proposed term as in the SYCP3 and SYCP2 reviews.

## Deep research

Provider deep research (`just deep-research-openscientist human SYCE1`) was started by
the coordinator at 04:09 UTC on 2026-12-05. At 05:07 UTC, 58 minutes later and about
15 minutes after everything else for this gene was finished, the run was still in
progress and no `SYCE1-deep-research-openscientist.md` had been written (its log had not
advanced past start-up). **This review was therefore made without provider deep
research.** It rests on the UniProt record, the GOA-cited publications, the additional
publications listed under "Sources read", the PANTHER tree extract and ontology and
annotation look-ups. If the report arrives later it should be read against this review
and any disagreement recorded here and in the reference's `reference_review`; the
report itself must not be edited.
