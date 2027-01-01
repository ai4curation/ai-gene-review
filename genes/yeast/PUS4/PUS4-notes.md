# PUS4 (YNL292W, UniProt P48567) curation notes

## Session 2026-12-09

### Deep research status

- `just deep-research-falcon yeast PUS4 --fallback perplexity-lite` failed: falcon
  returned "403 Failed to authenticate" and the perplexity-lite fallback returned
  "HTTP error: 401 ... You exceeded your current quota". No falcon or perplexity file
  was written.
- Fallback: the `cyberian` provider (Claude Code research). The first run timed out
  ("Agent did not complete within 1800s"); a second run wrote
  `PUS4-deep-research-cyberian.md` (2026-12-09).
- `just mod-description-deep-research yeast PUS4` wrote the SGD description
  (`PUS4-deep-research-sgd.md`).

### Literature summary

- Pus4 is the TruB-family tRNA:Psi55 synthase, the only enzyme forming Psi55, in both
  cytoplasmic and mitochondrial tRNAs [source: PMID:9358157 "These results allow the formal identification of the protein encoded by the yeast ORF YNL292w as the only enzyme responsible for the formation of Psi55 which is almost universally conserved in tRNAs."] [source: PMID:9358157 "the same gene product is responsible for Psi55 formation in tRNAs of both cellular compartments."]. Deletion has no significant growth effect [source: PMID:9358157 "which has no significant effect on the growth of yeast cells"].
- Pus4 also pseudouridylates a small set of mRNAs at tRNA-T-loop-like motifs
  [source: PMID:25219674 "each of the 3 PUS4 dependent sites (in TEF2, MPM1, and ICL2) resided in a ‘RRUUCNA’ motif"] [source: PMID:25192136 "the mRNA targets of Pus4 and Pus7 contained clear consensus sites in agreement with the known sequence requirements for these enzymes to modify their canonical tRNA targets"] [source: PMID:25353621 "Pus4p is necessary for the pseudouridylation of site 239 in TEF1 mRNA"].
- In vitro, Pus4 binds and modifies RNAs that differ in structure from tRNA
  [source: PMID:42342388 "the Saccharomyces cerevisiae TruB ortholog Pus4 binds and modifies RNAs that differ in secondary structure from its established tRNA substrates in vitro."].
- Non-catalytic roles: overexpression causes a Gcd- phenotype that does not require
  catalytic activity [source: PMID:10713174 "the Gcd(-) phenotype of high-copy-number PUS4 (hcPUS4) did not require PUS4 enzymatic activity"]; Pus4 can form a prion, [BIG+]
  [source: PMID:34545808 "the pseudouridine synthase Pus4/TruB, can act as a prion, endowing yeast with greater proliferation rates at the cost of a shortened lifespan."].

### SGD description check

SGD: "Pseudouridine synthase; catalyzes only the formation of pseudouridine-55 (Psi55),
a highly conserved tRNA modification, in mitochondrial and cytoplasmic tRNAs; also
responsible for pseudouracil modification of some mRNAs; PUS4 overexpression leads to
translational derepression of GCN4 (Gcd- phenotype)". Psi55 specificity and dual
compartment: PMID:9358157. mRNA: PMID:25219674, PMID:25192136, PMID:25353621. Gcd-:
PMID:10713174. "pseudouracil modification" is loose wording (the modified nucleoside is
pseudouridine in RNA), not a factual error. The description omits the [BIG+] prion
(PMID:34545808). Verdict VERIFIED.

## Metabolic model (iMM904) assignment

**Model reaction.** In the BiGG iMM904 model (reaction `YUMPS`; JSON from
http://bigg.ucsd.edu/static/models/iMM904.json, sha256
1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f, the copy used by the
reaction alignment), YNL292W is assigned only to `YUMPS` "YUMP synthetase":
`r5p_c + ura_c <=> psd5p_c + h2o_c` (reversible, cytosol), GPR
`YFL001W or YPL212C or YGL063W or YNL292W` (DEG1/PUS3, PUS1, PUS2, PUS4). In the same
JSON, `psd5p_c` takes part in no other reaction, so it is a dead-end metabolite and
YUMPS cannot carry steady-state flux (checked by listing every reaction that uses
`psd5p_c`). The reaction corresponds to RHEA:18337 (D-ribose 5-phosphate + uracil =
psi-UMP + H2O; EC 4.2.1.70, "pseudouridylate synthase"), found by querying Rhea for
EC 4.2.1.70.

**What PUS4 actually does.** Pus4 isomerizes uridine 55 to pseudouridine within
tRNA, and some uridines within mRNA. The substrate and product are nucleotides inside
an RNA chain; free uracil, ribose 5-phosphate and pseudouridine 5'-phosphate are not
involved.

- [source: PMID:9358157 "The purified Pus4p catalyzes the formation of pseudouridine-55 in T7 in vitro transcripts of several yeast tRNA genes."]
- [source: PMID:42342388 "The isomerization of uridine (U) to pseudouridine (Ψ) is catalyzed by members of the pseudouridine synthase (Pus) family throughout all domains of life."]
- [source: PMID:31907295 "This RNA modification is introduced on the RNA by site-specific transglycosylation of uridine (U), a process mediated by pseudouridine synthases."]

**Is any enzyme known to make free pseudouridine 5'-phosphate from uracil + ribose
5-phosphate?** The reaction of EC 4.2.1.70 is catalysed by pseudouridine-5'-phosphate
glycosidase (E. coli YeiN/PsuG, Arabidopsis PUMY), and the characterized enzymes run
it in the degradative direction:

- [source: PMID:18591240 "catalyzes the conversion of pseudouridine 5'-phosphate to uracil and ribose 5-phosphate in a divalent cation-dependent manner."] [source: PMID:18591240 "Though this reaction is easily reversible, the association of YeiN with pseudouridine kinase indicates that it serves physiologically to metabolize pseudouridine 5'-phosphate rather than to form it."]
- [source: PMID:31907295 "pseudouridine is catabolized in the peroxisome by (1) a pseudouridine kinase (PUKI) from the PfkB family that generates 5'-pseudouridine monophosphate (5'-ΨMP) and (2) a ΨMP glycosylase (PUMY) that hydrolyzes ΨMP to uracil and ribose-5-phosphate."]
- [source: PMID:23066817 "In this pathway, Ψ is first converted to Ψ 5'-monophosphate (ΨMP) by Ψ kinase and then ΨMP is degraded by ΨMP glycosidase to uracil and ribose 5-phosphate."]
- The fungal distribution is patchy [source: PMID:31907295 "some fungi and most animals (except mammals) possess a PUMY-PUKI fusion protein, likely in mitochondria."].

**Does S. cerevisiae have a pseudouridine-5'-phosphate glycosidase?** UniProt queries
run 2026-12-09:

- `(xref:pfam-PF04227) AND (taxonomy_id:4932)` (PF04227, the ΨMP glycosidase /
  Indigoidine_A family, across all S. cerevisiae strains): 0 entries. The same query for
  `organism_id:559292`: 0 entries.
- `(xref:interpro-IPR007342) AND (proteome:UP000002311)`: 0 entries.
- `(xref:pfam-PF04227) AND (taxonomy_id:4751)` (Fungi): at least 500 entries, including
  Schizosaccharomyces pombe Q9USY1 and Lachancea fermentati A0A1G4M689, so the family
  is present in other yeasts but was not found in S. cerevisiae.

These are database queries, not a full homology search. They are consistent with
S. cerevisiae lacking the known pseudouridine catabolic enzyme, but they do not prove
that no other yeast protein can catalyse the reaction.

**Verdict.**

- `YUMPS` with PUS4 (and with PUS1, PUS2 and DEG1/PUS3): **not supported; the
  assignment is wrong.** Pus4 is an RNA-modifying isomerase. The gene-reaction link
  appears to rest on the shared phrase "pseudouridine/pseudouridylate synthase"
  (EC 5.4.99.x tRNA isomerases versus EC 4.2.1.70 "pseudouridylate synthase").
- In organisms that have it, the EC 4.2.1.70 reaction belongs to pseudouridine
  catabolism (ΨMP -> uracil + ribose 5-phosphate), not to synthesis. I found no
  report of a yeast enzyme that makes free ΨMP from uracil and ribose 5-phosphate, and
  no PF04227/IPR007342 protein in S. cerevisiae. The literature checked does not
  establish whether free pseudouridine released by RNA turnover in S. cerevisiae is
  phosphorylated, degraded or excreted.
- **Correct reaction for PUS4:** tRNA uridine55 isomerization, RHEA:42532 (uridine(55)
  in tRNA = pseudouridine(55) in tRNA; EC 5.4.99.25), plus mRNA uridine
  isomerization, RHEA:56644. Both are macromolecule modifications that a
  genome-scale metabolic model normally leaves out. The appropriate fix is to remove
  PUS4 from the YUMPS GPR. Because no S. cerevisiae gene is known to catalyse YUMPS and
  `psd5p_c` is a dead end, the reaction itself could be deleted, or kept as an orphan
  with no GPR if the modellers have another reason for it.

### Cyberian deep-research cross-check

- The report cites endogenous-locus GFP placing Pus4 in the nucleolus. Verified in the
  cached full text of PMID:34545808: "In naïve cells, Pus4 consistently localized to the
  nucleolus, as has been previously reported". This is now quoted on the nucleus rows.
  A nucleolus row was not added, because it would be a descendant of the nucleus term
  the gene already carries.
- The report also cites Nanopore studies (PMID:40654949 and a 2024 T-loop study) that
  confirm Psi55 loss in pus4 cells across cytosolic and mitochondrial tRNAs, and a
  catalytic-dead R286K allele. These were not read here; none would change an
  annotation decision.
- Nothing in the report addresses free pseudouridine or pseudouridine 5'-phosphate
  metabolism, so it does not bear on the iMM904 verdict above.

## 2026-12-19 update after PR review

- Mitochondrial tRNA pseudouridine synthesis (GO:0070902): added as a NEW IMP row and
  as a second core process. The earlier note that the nanopore papers would not change an
  annotation decision was wrong. The peer-reviewed study is now cached with full text
  [source: PMID:42500817 "Out of the 24 yeast mt-tRNAs, we found that 23 were modified at position 55 by Pus4 (Supplementary Table S9). The exception was mt-tRNAAsp(GUC), which has a guanosine at position 55 and therefore cannot be pseudouridylated."]. GO:0031119 stays
  for the cytoplasmic half, since GO has no cytoplasmic-tRNA child.
- GO_REF:0000120 GO:0009982 row (WITH/FROM includes RHEA:56644, mRNA): the MODIFY now
  lists both GO:0160148 and an NTR for mRNA pseudouridine synthase activity. Walking the
  GO:0009982 branch in OLS returned 19 descendants (tRNA, rRNA and snRNA terms only), so
  there is no mRNA MF term; the proposal is in `proposed_new_terms`.
- GO:1990481 IBA row: the node is the family root PTN000349172 at LUCA, not an
  opisthokont node; the seeds' common ancestor PTN000349174 (Opisthokonts) is 3 steps
  below it. Recorded a propagation_review: the transfer to Pus4 is sound (Pus4 is a seed),
  but the placement is a TOO_DEEP candidate for the family.
- Nucleolus (GO:0005730): added as a NEW IDA row from the endogenous-locus GFP imaging in
  PMID:34545808, beside the nucleus rows. My earlier reason for declining it applied the
  NEW-process redundancy rule to a location, which is not what that rule covers. It is not
  a core location.
- Added a BIOLOGY knowledge gap for the unknown mitochondrial import route.
