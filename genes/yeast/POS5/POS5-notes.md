# POS5 (YPL188W, UniProt Q06892) curation notes

## Session 2026-12-09

### Deep research status

- `just deep-research-falcon yeast POS5 --fallback perplexity-lite` failed: falcon
  returned "403 Failed to authenticate" and the perplexity-lite fallback returned
  "HTTP error: 401 ... You exceeded your current quota". No falcon or perplexity file
  was written.
- Fallback: the `cyberian` provider (Claude Code research) was run instead; see
  `POS5-deep-research-cyberian.md` (written 2026-12-09). Its claims were spot-checked against the cited papers; see below.
- `just mod-description-deep-research yeast POS5` wrote the SGD description
  (`POS5-deep-research-sgd.md`).

### Literature summary

- Pos5 was found in a hyperoxia-sensitivity screen and shown to be a matrix NADH
  kinase [source: PMID:12727869 "We show here that in Saccharomyces cerevisiae, mitochondrial NADPH is largely provided by the product of the POS5 gene."] [source: PMID:12727869 "recombinant Pos5p has NADH kinase activity. Pos5p is localized to the mitochondrial matrix of yeast"].
- Independent biochemistry found activity on both NADH and NAD+ [source: PMID:12912900 "the POS5 gene product utilizes ATP to phosphorylate both NADH and NAD(+), with a twofold preference for NADH."]. The same paper links pos5 loss to mtDNA instability and
  oxidative damage of mitochondrial proteins.
- Crystal structure and kinetics explain the NADH preference [source: PMID:21730068 "The mitochondrial protein Pos5 of Saccharomyces cerevisiae shows much higher NADH kinase than NAD kinase activity and is therefore referred to as NADH kinase."] [source: PMID:21730068 "conversion of the Arg-293 into a His residue reduced the ratio of NADH kinase activity to NAD kinase activity from 8.6 to 2.1."].
- Pos5 is the only known matrix NADH kinase and the main matrix NADPH source; it is
  needed for efficient Fe-S cluster biogenesis [source: PMID:20889970 "Pos5p is the only known NADH kinase in the mitochondrial matrix. The enzyme phosphorylates NADH to NADPH and is the major source of NADPH in the matrix."].
- Division of labour among the three yeast NAD(H) kinases [source: PMID:16760478 "Utr1 and Pos5 are responsible for essentially all NAD/NADH kinase activity in vivo"] [source: PMID:16760478 "a quantitative growth phenotype of pos5 and its arginine auxotrophy were repaired by plasmid-borne POS5 but not UTR1 or ADH1-driven YEF1."]. Shi et al. classed all three
  as ATP-NADH kinases [source: PMID:15978040 "the three NAD kinase homologues were biochemically identified as ATP-NADH kinases."].
- Pre-cloning biochemistry: mitochondrial NADH kinase was NADH-specific and NAD+ kinase
  was extra-mitochondrial [source: PMID:2547755 "NADH-specific kinase was localized exclusively in the mitochondria, and NAD+-specific kinase was distributed in the microsomal and cytosol fractions but not in the mitochondria."]. UniProt's Km values for Q06892
  (105 uM NADH, 2.1 mM ATP) come from this 1989 purification of the native
  mitochondrial enzyme, which predates the cloning of POS5; the attribution to Pos5 is
  reasonable (Pos5 is the only matrix NADH kinase) but is an inference.
- Downstream roles (non-core, NADPH-dependent): respiratory chain activity
  [PMID:22011405], CoQ biosynthesis [source: PMID:41926382 "CoQ6 level in ΔScpos5 was decreased to 0.2-fold of that in the wild-type strain."].

### SGD description check

SGD: "Mitochondrial NADH kinase; preferentially phosphorylates NADH; required for the
response to oxidative stress". All three claims trace to PMID:12727869, PMID:12912900,
PMID:21730068 and PMID:7586028 (the pos5 peroxide-sensitivity complementation group).
Verdict VERIFIED.

## Metabolic model (iMM904) assignment

**Model reactions.** In the BiGG iMM904 JSON (`~/.cache/gem-reaction-alignment/iMM904.json`,
used by the reaction alignment), YPL188W appears in two reactions:

- `NADK` (cytosol): `atp_c + nad_c -> adp_c + h_c + nadp_c`, GPR
  `YJR049C or YEL041W or YPL188W` (UTR1, YEF1, POS5).
- `NADKm` (mitochondrion): `atp_m + nad_m -> adp_m + h_m + nadp_m`, GPR
  `YEL041W or YJR049C or YPL188W`.

No NADH kinase reaction (RHEA:12260, `atp + nadh -> adp + nadph + h`) exists in the
model; the alignment reports RHEA:12260 as NOT_IN_MODEL.

**What the literature supports.**

1. The physiological reaction of Pos5 is NADH kinase in the mitochondrial matrix.
   - [source: PMID:12727869 "recombinant Pos5p has NADH kinase activity. Pos5p is localized to the mitochondrial matrix of yeast"]
   - [source: PMID:20889970 "The enzyme phosphorylates NADH to NADPH and is the major source of NADPH in the matrix."]
   - Full text of PMID:12727869 (PMC156083, read on pmc.ncbi.nlm.nih.gov; not in the
     local cache): "The recombinant enzyme also exhibits weak NAD+ kinase activity;
     however, this activity is ∼50-fold lower than the NADH kinase activity." and
     "mitochondrial NADH kinase activity was greatly reduced in the pos5Δ mutant, while
     NAD+ kinase activity was largely unaffected."
2. Pos5 does phosphorylate NAD+ in vitro, but weakly, and the size of the preference
   differs between studies:
   - about twofold [source: PMID:12912900 "the POS5 gene product utilizes ATP to phosphorylate both NADH and NAD(+), with a twofold preference for NADH."];
   - about 50-fold in activity (PMID:12727869 full text, above);
   - an NADH:NAD kinase activity ratio of 8.6 [source: PMID:21730068 "reduced the ratio of NADH kinase activity to NAD kinase activity from 8.6 to 2.1."]. The full text of
     PMID:21730068 (PMC3191039, Table 4; not in the local cache) gives Km 0.19 mM for
     NADH and 4.5 mM for NAD+, and kcat/Km of 85 versus 1.6 (mM-1 s-1), about a 50-fold
     difference in catalytic efficiency. Its text reads: "Catalytic activities of Pos5
     were characterized by high NADHK activity, i.e. by high kcat and low Km for NADH,
     and also by low NADK activity, i.e. low kcat and high Km for NAD+".
   - The structural basis (Arg-293) is a dedicated NADH-selectivity determinant
     conserved in Pos5 homologs [source: PMID:21730068 "Arg-293 and Ser-272 were highly conserved in Pos5 homologs (putative NADH kinases), but not in putative NAD kinases."].

3. Miyagi et al. (2009) argue that the NAD+ kinase activity of Pos5 is physiologically
   relevant, as one of two routes to matrix NADPH:
   - [source: PMID:19158096 "This study demonstrates that the mitochondrial NADH kinase reaction is dispensable as a source of mitochondrial NADPH and emphasizes the importance of the NAD kinase reaction, followed by the mitochondrial NADP(+)-dependent dehydrogenase reaction."]
   - [source: PMID:19158096 "In addition, Pos5p is confirmed to have a considerably higher NADH kinase activity than NAD kinase activity. Taking these results together, it is proposed that there are two sources of mitochondrial NADPH in yeast: one is the mitochondrial Pos5p-NADH kinase reaction and the other is the mitochondrial Pos5p-NAD kinase reaction followed by the mitochondrial NADP(+)-dependent acetaldehyde dehydrogenase reaction."]
   - How strong this is: the "dispensable" result comes from replacing Pos5 with
     mitochondrially targeted NAD+-preferring kinases (Utr1, E. coli YfjB), not from
     measuring Pos5's own NAD+ kinase flux. For Pos5 itself the authors write
     (full text, PMC2658050, not in the local cache): "Although the NAD kinase activity
     of Pos5p was demonstrated to be lower than its NADH kinase activity (Tables 2 and
     3 and Fig. 4), we assume that the former should be functional in mitochondria."
     Their Table 2 gives Pos5 Km 5.3 mM (NAD+) versus 0.49 mM (NADH) and Vmax/Km 0.98
     versus 121, a roughly 120-fold preference for NADH. They also show the NADH kinase
     reaction matters in vivo: "the mitochondrial NADH kinase reaction is
     indispensable in the absence of Ald4p, i.e. that the mitochondrial NADH kinase
     reaction is physiologically significant."

**Verdict.**

- `NADKm` with POS5: **partly supported.** Pos5 is the right enzyme in the right
  compartment, and its NAD+ kinase activity is real in vitro (shown by four
  independent groups), but it is the minor activity: the NAD+ Km is in the millimolar
  range and the catalytic efficiency is about 50-fold (PMID:21730068) to 120-fold
  (PMID:19158096) lower than with NADH. PMID:19158096 proposes that this activity,
  coupled to Ald4, is a second source of matrix NADPH, so a mitochondrial NAD+ kinase
  reaction for POS5 is defensible as a secondary reaction. It should not be the only
  Pos5 reaction: the model's main error is the missing NADH kinase reaction, not the
  presence of this one.
- `NADKm` with UTR1 (YJR049C) or YEF1 (YEL041W): **not supported** by this review.
  Both are described as cytosolic [source: PMID:16760478 "UTR1, cytosolic NAD kinase, and YEF1, a UTR1-homologous gene we characterized as encoding a low specific activity cytosolic NAD kinase"]. (Full adjudication belongs in UTR1 and YEF1 reviews.)
- `NADK` (cytosolic) with POS5: **not supported.** Pos5 is a matrix enzyme
  [source: PMID:12727869 "Pos5p is localized to the mitochondrial matrix of yeast"]. Bieganowski
  et al. allow only that the cytoplasm is "exposed to mitochondrial NAD/NADH kinase
  during the transit of the molecule" [PMID:16760478], which is not a cytosolic
  activity a model should carry.
- **Correct reaction:** a mitochondrial NADH kinase, `atp_m + nadh_m -> adp_m + h_m +
  nadph_m` (RHEA:12260; EC 2.7.1.86; GO:0042736 NADH kinase activity), with GPR
  `YPL188W`, alongside the existing mitochondrial NAD+ kinase reaction (`NADKm`) kept
  for POS5 as its secondary activity (PMID:19158096).
  The distinction matters for flux balance: NADH kinase converts matrix NADH (reducing
  equivalents) straight into NADPH, while NAD+ kinase plus a dehydrogenase does not.

**Caveats.** I did not test how the model behaves with the corrected reaction. The
in vivo direction of the matrix NAD(H)/NADP(H) balance also depends on NADP(H)
phosphatase activity, which is mentioned in PMID:12727869 but not reviewed here.

### Cyberian deep-research cross-check

- The cyberian report surfaced Miyagi et al. 2009 (PMID:19158096), which I had missed
  in my own search; its abstract and the PMC full text were read and it is now cited
  above and in the review. The report's kinetic values for it (Km 0.49 mM NADH,
  5.3 mM NAD+) match Table 2 of the PMC full text.
- The report's kinetic values for PMID:21730068 (kcat about 16 versus 7 s-1; Km 0.19
  versus 4.5 mM) match Table 4 of the PMC full text.
