# PUS2 (YGL063W, UniProt P53167) curation notes

## Session 2026-12-09

### Deep research status

- `just deep-research-falcon yeast PUS2 --fallback perplexity-lite` failed: falcon
  returned "403 Failed to authenticate" and the perplexity-lite fallback returned
  "HTTP error: 401 ... You exceeded your current quota". No falcon or perplexity file
  was written.
- Fallback: the `cyberian` provider (Claude Code research) was run instead; see
  `PUS2-deep-research-cyberian.md` (written 2026-12-09). Its claims were spot-checked against the cited papers; see below.
- `just mod-description-deep-research yeast PUS2` wrote the SGD description
  (`PUS2-deep-research-sgd.md`).

### Literature summary

- Pus2 is a TruA-family (PUS1/PUS2-like) pseudouridine synthase that modifies
  positions 27 and 28 of mitochondrial tRNAs; the same positions in cytoplasmic tRNAs
  are modified by its paralog Pus1 [source: PMID:17684231 "Our results demonstrate that Pus2p is a mitochondrial-specific tRNA:Psi-synthase acting at positions 27 and 28 in tRNAs."] [source: PMID:17684231 "here we show the existence of an enzyme specifically dedicated to mitochondrial tRNA modification (Pus2p), the corresponding modification in cytoplasmic tRNAs being catalyzed by another protein (Pus1p)."].
- Catalytic Asp56 was tested in vivo [source: PMID:17684231 "The importance of the Asp56 residue in the conserved ARTD motif of the Pus2p catalytic site is demonstrated in vivo."].
- Mitochondrial targeting without a classical presequence [source: PMID:17684231 "in spite of the absence of a characteristic N-terminal targeting signal, our data strongly suggest an efficient and rapid targeting of Pus2p in yeast mitochondria."]. The
  cached record is abstract-only, so the exact localization assay was not read here.
- Pseudo-seq found a small set of Pus2-dependent mRNA sites [source: PMID:25192136 "Pus2, a close paralog of Pus1, had 14 mRNA targets with a weak sequence consensus distinct from Pus1"]. How a mitochondria-dedicated enzyme reaches nucleus-encoded mRNAs is
  not explained in the literature I checked.
- PANTHER places PUS2 below a Saccharomycetaceae duplication node (PTN000124777) that
  separates it from Pus1 (SGD:S000006133); SGD describes PUS1/PUS2 as whole-genome
  duplication paralogs.

### SGD description check

SGD: "Mitochondrial tRNA:pseudouridine synthase; acts at positions 27 and 28, but not
at position 72; efficiently and rapidly targeted to mitochondria, specifically dedicated
to mitochondrial tRNA modification; mutation also affects pseudouridylation of some
nuclear-encoded mRNAs; PUS2 has a paralog, PUS1, that arose from the whole genome
duplication". Positions 27/28, mitochondrial dedication and targeting: PMID:17684231.
mRNA: PMID:25192136. "but not at position 72" is not in the cached abstract of
PMID:17684231 (abstract-only cache); not traced. Verdict UNVERIFIED (the position-72
claim could not be traced).

## Metabolic model (iMM904) assignment

**Model reaction.** In the BiGG iMM904 model (reaction `YUMPS`; JSON from
http://bigg.ucsd.edu/static/models/iMM904.json, sha256
1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f, the copy used by the
reaction alignment), YGL063W is assigned only to `YUMPS` "YUMP synthetase":
`r5p_c + ura_c <=> psd5p_c + h2o_c` (reversible, cytosol), GPR
`YFL001W or YPL212C or YGL063W or YNL292W` (DEG1/PUS3, PUS1, PUS2, PUS4). In the same
JSON, `psd5p_c` takes part in no other reaction, so it is a dead-end metabolite and
YUMPS cannot carry steady-state flux (checked by listing every reaction that uses
`psd5p_c`). The reaction corresponds to RHEA:18337 (D-ribose 5-phosphate + uracil =
psi-UMP + H2O; EC 4.2.1.70, "pseudouridylate synthase"), found by querying Rhea for
EC 4.2.1.70.

**What PUS2 actually does.** Pus2 isomerizes uridines 27 and 28 to pseudouridine
within mitochondrial tRNAs. Substrate and product are nucleotides inside an RNA chain;
free uracil, ribose 5-phosphate and pseudouridine 5'-phosphate are not involved.

- [source: PMID:17684231 "Our results demonstrate that Pus2p is a mitochondrial-specific tRNA:Psi-synthase acting at positions 27 and 28 in tRNAs."]
- [source: PMID:42342388 "The isomerization of uridine (U) to pseudouridine (Ψ) is catalyzed by members of the pseudouridine synthase (Pus) family throughout all domains of life."]
- [source: PMID:31907295 "This RNA modification is introduced on the RNA by site-specific transglycosylation of uridine (U), a process mediated by pseudouridine synthases."]

The model also puts YUMPS in the cytosol, whereas Pus2 is mitochondrial.

**Is any enzyme known to make free pseudouridine 5'-phosphate from uracil + ribose
5-phosphate?** The reaction of EC 4.2.1.70 is catalysed by pseudouridine-5'-phosphate
glycosidase (E. coli YeiN/PsuG, Arabidopsis PUMY), and the characterized enzymes run
it in the degradative direction:

- [source: PMID:18591240 "catalyzes the conversion of pseudouridine 5'-phosphate to uracil and ribose 5-phosphate in a divalent cation-dependent manner."] [source: PMID:18591240 "Though this reaction is easily reversible, the association of YeiN with pseudouridine kinase indicates that it serves physiologically to metabolize pseudouridine 5'-phosphate rather than to form it."]
- [source: PMID:31907295 "pseudouridine is catabolized in the peroxisome by (1) a pseudouridine kinase (PUKI) from the PfkB family that generates 5'-pseudouridine monophosphate (5'-ΨMP) and (2) a ΨMP glycosylase (PUMY) that hydrolyzes ΨMP to uracil and ribose-5-phosphate."]
- [source: PMID:23066817 "In this pathway, Ψ is first converted to Ψ 5'-monophosphate (ΨMP) by Ψ kinase and then ΨMP is degraded by ΨMP glycosidase to uracil and ribose 5-phosphate."]
- [source: PMID:31907295 "some fungi and most animals (except mammals) possess a PUMY-PUKI fusion protein, likely in mitochondria."]

**Does S. cerevisiae have a pseudouridine-5'-phosphate glycosidase?** UniProt queries
run 2026-12-09:

- `(xref:pfam-PF04227) AND (taxonomy_id:4932)` (PF04227, the ΨMP glycosidase /
  Indigoidine_A family, across all S. cerevisiae strains): 0 entries. The same query for
  `organism_id:559292`: 0 entries.
- `(xref:interpro-IPR007342) AND (proteome:UP000002311)` (IPR007342 is
  "Pseudouridine-5'-phosphate glycosidase", PsuG, integrating PF04227): 0 entries.
- Positive control: `(xref:pfam-PF04227) AND (taxonomy_id:4751)` (Fungi) returns at
  least 500 entries, including Schizosaccharomyces pombe Q9USY1 and Lachancea fermentati
  A0A1G4M689, so the query works and the family occurs in other yeasts.

These are database queries, not a full homology search. They are consistent with
S. cerevisiae lacking the known pseudouridine catabolic enzyme, but they do not prove
that no other yeast protein can catalyse the reaction.

**Verdict.**

- `YUMPS` with PUS2 (and with PUS1, PUS4 and DEG1/PUS3): **not supported; the
  assignment is wrong.** Pus2 is a mitochondrial RNA-modifying isomerase. The
  gene-reaction link appears to rest on the shared phrase
  "pseudouridine/pseudouridylate synthase" (EC 5.4.99.x tRNA isomerases versus
  EC 4.2.1.70 "pseudouridylate synthase").
- In organisms that have it, the EC 4.2.1.70 reaction belongs to pseudouridine
  catabolism (ΨMP -> uracil + ribose 5-phosphate), not to synthesis. I found no
  report of a yeast enzyme that makes free ΨMP from uracil and ribose 5-phosphate, and
  no PF04227/IPR007342 protein in S. cerevisiae. The literature checked does not
  establish whether free pseudouridine released by RNA turnover in S. cerevisiae is
  phosphorylated, degraded or excreted.
- **Correct reaction for PUS2:** mitochondrial tRNA uridine27/28 isomerization,
  RHEA:42560 (uridine(27/28) in mitochondrial tRNA = pseudouridine(27/28) in
  mitochondrial tRNA; EC 5.4.99.44). This is a macromolecule modification that a
  genome-scale metabolic model normally leaves out. The appropriate fix is to remove
  PUS2 from the YUMPS GPR. Because no S. cerevisiae gene is known to catalyse YUMPS and
  `psd5p_c` is a dead end, the reaction itself could be deleted, or kept as an orphan
  with no GPR if the modellers have another reason for it.

### Cyberian deep-research cross-check

- The cyberian report states that the full text of PMID:17684231 found Psi72 formation
  in mt-tRNA iMet unaffected by pus1 or pus2 deletion, which would support the SGD
  "not at position 72" clause. I could not retrieve that full text, so the SGD
  reference stays UNVERIFIED on that clause.
- It also cites a 2025/2026 Nanopore study of mitochondrial tRNA modifications
  (PMID:40654949) that assigns most mt-tRNA Psi27/Psi28 sites to Pus2. Not read here;
  it would not change any annotation decision.
- It notes that the SGD nucleus annotation for Pus2 is phylogenetically inferred and
  that no experimental evidence for a nuclear pool of Pus2 was found, in agreement with
  the MARK_AS_OVER_ANNOTATED verdict on that IBA row.

## 2026-12-19 update after PR review

- The PMC full text of PMID:17684231 (PMC1986808) is now cached, which closes the three
  points left open above as "abstract-only":
  - Position 72: [source: PMID:17684231 "The data presented demonstrate that Pus2p is a yeast mitochondrial RNA:Ψ-synthase acting at positions 27 and 28, but not at position 72."]
    The SGD description is now VERIFIED on that clause.
  - Localization assay: [source: PMID:17684231 "we showed by Western Blot analysis that the S10 cell-free soluble extract is devoid of HA-tagged Pus2p"]. This is a soluble/insoluble
    fractionation, so it does not resolve a submitochondrial compartment.
  - Compartment partition with Pus1: [source: PMID:17684231 "However, it has a strict cytoplasmic/nuclear localization and therefore only modifies cytoplasmic tRNAs in vivo. In contrast, Pus2p is very rapidly targeted to mitochondria and is not present in a yeast soluble cell fraction."]
- Nucleus IBA row: the failure mode is now COMPARTMENT_OR_COMPLEX_MISMATCH. By the tree
  four of the five seeds are SF4 orthologs of PUS2 and only Pus1 is a paralog; the
  objection is that the ancestral dual localization was partitioned after the
  Saccharomycetaceae duplication, not that the donors are the wrong kind of homolog.
- Mitochondrial matrix (GO:0005759): not added. Only one positive line (the substrates,
  mitochondrial tRNAs, are matrix species). Pus2 has no presequence [source: PMID:17684231 "no clear mitochondrial signal peptide was found at the N-terminus of Pus2p"], the
  fractionation does not resolve the sub-compartment, and the cyberian report says
  organellar proteomics placed Pus2 in an "ambiguous" submitochondrial class. That falls
  short of the two independent lines `projects/ORGANELLES.md` asks for.
- Added a BIOLOGY knowledge gap for the unknown import route, which the paper itself
  leaves open [source: PMID:17684231 "This indicates that Pus2p probably uses another mechanism for efficient transport into mitochondria."].
- The iMM904 citation above now names the BiGG model URL and file hash instead of a
  user-local cache path.
