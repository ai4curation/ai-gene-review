# SRL (sarcalumenin, Q86TD4) — curation notes

Curated 2026-12-19. No external deep-research provider was configured in this
environment (`just deep-research human SRL --provider perplexity --fallback openai`
reported `Provider 'perplexity' not available. Available: openscientist, claude_code`),
so there is no `SRL-deep-research-<provider>.md`. Everything below was gathered by
hand from the primary literature and from database records, with provenance inline.

## What the gene makes

*SRL* encodes two long-known proteins from one transcription unit by alternative
splicing of a single large cassette exon. This was established in rabbit:

> "The cDNA is identical to that encoding the 53-kDa glycoprotein except that it
> contains an in-frame insertion of 1308 nucleotides near its 5' end, apparently
> resulting from alternative splicing. The protein encoded by the cDNA would
> contain a 19-residue NH2-terminal signal sequence and a 453-residue
> COOH-terminal sequence identical to the 53-kDa glycoprotein. It would also
> contain a 436-amino acid insert between these sequences. This insert would be
> highly acidic, suggesting that it might bind Ca2+."
> [PMID:2762314]

The same paper localised the protein and named it:

> "The protein was shown to be located in the lumen of the sarcoplasmic reticulum
> and to be associated through Ca2+ with the membrane. We propose that this
> lumenal Ca2+ binding glycoprotein of the sarcoplasmic reticulum be designated
> \"sarcalumenin.\"" [PMID:2762314]

The Ca²⁺ chemistry sits **entirely in the acidic insert**, i.e. only in the long
form:

> "Sarcalumenin was shown to bind up to 400 nmol of Ca2+/mg of protein at pH 7.5,
> which is equivalent to binding of approximately 35 mol of Ca2+/mol of protein.
> The apparent dissociation constant was 300 microM in the presence of 20 mM KCl
> and 600 microM in 150 mM KCl. **The 53-kDa glycoprotein did not bind any Ca2+
> under the conditions examined.**" [PMID:2112542]

Both forms sit in the longitudinal (non-junctional) SR beside SERCA:

> "The colocalization of the 53-kDa glycoprotein and sarcalumenin with the
> Ca2(+)-ATPase and the Ca2+ binding properties of sarcalumenin suggest that the
> glycoproteins may be involved in the sequestration of Ca2+ in the nonjunctional
> regions of the sarcoplasmic reticulum." [PMID:2112542]

So: **long form = Ca²⁺ buffer; short form = the same C-terminal domain without the
buffer, function unknown.** The current review summarises the short form's function
as still unclear [PMID:36899851, "identical to the COOH-terminal half of SAR and
unable to bind Ca2+, with a function that currently remains unclear"].

## Mouse knockout phenotypes (the basis for most annotation)

* **Yoshida 2005** — the core phenotype paper. "SAR-deficient skeletal muscle
  carrying irregular SR ultrastructures retained normal force generation but showed
  slow relaxation phases after contractions. A weakened Ca2+ uptake activity was
  detected in the SR prepared from mutant muscle, indicating that SAR contributes
  to Ca2+ buffering in the SR lumen and also to the maintenance of Ca2+ pump
  proteins. Cardiac myocytes from SAR-deficient mice showed slow contraction and
  relaxation accompanied by impaired Ca2+ transients" [PMID:15569689]. Note also
  "The mutant mice were apparently normal in growth, health, and reproduction".
* **Shimura 2008** — the SERCA2a link: "SAR was co-immunoprecipitated with SERCA2a
  in cDNA-transfected HEK293T cells and mouse ventricular muscles, and ...
  SERCA2a-mediated Ca2+ uptake was augmented when SAR was co-expressed ...
  Furthermore, SAR significantly prolonged the half-life of SERCA2a protein"
  [PMID:18006473].
* **Jiao 2009** — SAR is needed to sustain cardiac function under endurance
  exercise; SERCA2a protein fell 30% in trained SARKO hearts [PMID:19502553].
* **Zhao 2005** — the store-operated-Ca²⁺-entry paper, and the source of the GO
  annotation reviewed below. Read it carefully: the authors do **not** claim
  sarcalumenin participates in SOCE. "Enhanced SOCE was observed in the sar(-/-)
  muscles. Biochemical analysis revealed that sar(-/-) muscles contained
  significantly elevated expression of mitsugumin 29 (MG29) ... Our data suggest
  that systemic ablation of sarcalumenin caused enhanced resistance to muscle
  fatigue by **compensatory changes** in Ca2+ regulatory proteins that effect
  SOCE." [PMID:15998745]

## The interesting part: the long form's reading frame in GRCh38

This gene was curated to test Claude Conjecture 281, which asserts that the human
reference allele frameshifts an exon unique to the long form. **A conjecture page
is not literature and is cited nowhere in the review.** Everything below was
re-derived from UniProt, Ensembl, dbSNP, gnomAD and the Compara primate alignment;
the reproducible analysis is in `SRL-bioinformatics/` (`RESULTS.md`,
`frame_analysis.py`, `comparative_alleles.py`).

The structural claim checks out, and more cleanly than expected:

1. The long-form cassette exon is **chr16:4,206,727-4,208,104 = 1378 bp**, and
   1378 mod 3 = 1. Splicing it in shifts the frame.
2. rs58255304 is a **C homopolymer at chr16:4,206,755-4,206,759** inside that exon,
   28 bp from its donor end (dbSNP: REF `CCCCC`, ALT `CCCC` and `CCC`). Removing
   one C gives **1377 bp = 459 codons exactly**.
3. UniProt's long-form insert `VSP_060763` is **exactly 459 residues**, and the
   long isoform Q86TD4-1 is **932 aa = 20 + 459 + 453**. So UniProt's long form
   can only be read from the deletion allele.
4. Translating GRCh38 directly: the short-form control reproduces Q86TD4-2 (473 aa)
   residue for residue, and the reference-allele long form gives **486 aa** — the
   frame holds for 470 residues, then a stop 16 residues later, destroying the
   **entire 453-residue C-terminal domain** (the whole 53-kDa/G-domain half).
5. Ensembl agrees from the other direction: the two transcripts that splice in the
   full exon (ENST00000572111, ENST00001030358) are biotype
   **nonsense_mediated_decay** with **486-aa** translations, while every
   *protein-coding* long-form transcript uses an alternative 5′ donor that skips
   the homopolymer — 4,206,953 (1152 bp, in frame → **857 aa**: ENST00000990818,
   ENST00000967600, ENST00001030351) or 4,206,989 (1116 bp → **845 aa**:
   ENST00001030349). The analysis reproduces 857 and 845 exactly.
6. **No RefSeq or Ensembl transcript encodes the 932-aa protein.** MANE Select
   (ENST00000399609 / NM_001098814.2 / CCDS42113.1) is the short form; the other
   RefSeqs are isoform 3. UniProt Q86TD4-1 is the only database record of the
   full-length protein, and it is a *non-displayed* isoform resting on curator
   inference (`ECO:0000305`). UniProt also flags the one long-form clone in the
   entry as frameshifted [file:genes/human/SRL/SRL-uniprot.txt, "Sequence=CAD89901.1;
   Type=Frameshift"].
7. The computed 932-aa product differs from Q86TD4-1 at exactly **two** residues,
   both common coding SNPs in the same exon: Asn294Ser = **rs9924822**
   (chr16:4,207,285 T>C) and Ser296Ala = **rs9922726** (chr16:4,207,280 A>C).
   UniProt's long form therefore sits on a haplotype carrying the non-reference
   allele at all three sites.
8. At each of those three sites the non-reference allele is the **major** allele in
   gnomAD v4 genomes: rs58255304 deletion AF = 0.545 (AN 151,968; 24,102
   homozygotes), rs9924822-C 0.543, rs9922726-C 0.610. So the frame-disrupting
   reference allele runs at ~45%, and roughly a fifth of people are homozygous for
   it. (Ensembl/1000G gives rs58255304 MAF 0.4988 — the two alleles are close to
   50:50 worldwide; neither is rare.)
9. The reference allele is also **derived**. In the Ensembl Compara EPO primate
   alignment, human GRCh38 has 5 C at the homopolymer and **all 18 other rows have
   4 C** — bonobo, chimpanzee, gorilla, orangutan, gibbon, vervet, both macaques,
   mouse lemur, and every reconstructed ancestral node including the human-chimp
   ancestor. Human is likewise the minority state at chr16:4,207,280 (A vs C in
   15/16) and chr16:4,207,285 (T vs C in 11/16). This is consistent with the rabbit
   insert being **in frame** at 1308 nt [PMID:2762314].

### Genetics (context only; not used as GO evidence)

Recorded here for completeness, from catalogue records rather than from text I
could quote, so none of it is cited in the review YAML:

* rs58255304 is the lead variant of the GWAS Catalog **QRS duration** signal
  GCST90179162 (beta 0.0267, p = 2 × 10⁻¹²) from the multi-ancestry QT/JT/QRS
  meta-analysis of [PMID:36050321]; the variant appears only in that paper's
  supplementary data, not its text.
* The same variant is in credible sets for heart rate (GCST90476334/GCST90476338,
  [PMID:39024449]), pulse rate (GCST90691730, [PMID:40968291]) and **hypertrophic
  cardiomyopathy by MTAG only** (GCST90435257, [PMID:39966646]).
* It is a very strong **exon-usage and splice QTL** for exactly the exon in
  question: GTEx v10 skeletal muscle exon-level QTL for chr16:4,206,727-4,208,104
  (beta +0.60 for the deletion allele, p = 1.3 × 10⁻¹²⁶), LeafCutter sQTL for the
  distal-donor junction chr16:4,204,634-4,206,727 (beta +1.20, p = 1.6 × 10⁻²⁵⁴),
  and transcript-level QTL for ENST00000572111 (beta +1.00, p = 5 × 10⁻²²²); also
  heart atrial appendage and left ventricle [PMID:32913098]. The proximal-donor
  junction chr16:4,204,634-4,206,953 is an sQTL in FUSION muscle [PMID:31076557]
  with the tightly linked rs9924822 as lead. **Direction: the deletion allele
  favours the full-length exon; the reference allele shifts usage toward skipping
  and toward the frame-sparing proximal donor** — which is what the conjecture
  describes.
* Not verified: the conjecture's "0.39× as many reads" figure, the plasma
  long-form peptide effect attributed to rs9924822, and the contested
  Fenland/deCODE affinity results. No *SRL* pQTL appears in Open Targets for
  either variant; the only plasma-protein signal at this locus is for **ITGB6**
  (UKB-PPP, p = 7.7 × 10⁻¹⁵), a different gene, which is itself a reason to be
  careful with affinity-reagent readouts here. Note too that rs9924822 is a
  **missense** change in the long-form exon, so a peptide-level pQTL at that site
  could reflect the altered peptide escaping detection rather than less protein.
* The conjecture's own caveat — 13-20 tightly linked variants, any of which could
  be causal — stands, and I could not narrow it. rs9922726, rs9924822 and
  rs58255304 are all within 531 bp of each other inside the same exon.
* Honest caveat of my own: rs58255304 is a **1-bp indel in a homopolymer**, the
  worst class of variant for short-read calling and assembly. "Reference has 5 C,
  everything else has 4 C" is also exactly what a single-base error in GRCh38 would
  look like. Either reading gives the same curation conclusion.

## Review decisions

GOA has only 6 rows, none experimental (1 IBA, 3 IEA, 2 ISS). The whole functional
picture comes from rabbit biochemistry and mouse knockouts.

* **GO:0033017 sarcoplasmic reticulum membrane** and **GO:0033018 sarcoplasmic
  reticulum lumen** (IEA ×2 from UniProt SubCell, ISS ×2 from rabbit P13666):
  accepted. These rest on Leberer's direct localisation of the rabbit protein to
  the SR lumen with Ca²⁺-dependent membrane association [PMID:2762314], and the
  human protein carries a signal peptide and two N-glycosylation sequons
  (Asn281 `NVT`, Asn389 `NVS`, checked against the sequence), which independently
  require ER/SR-lumenal exposure. Not root-organelle terms, so the organelle
  policy does not apply; these are already sub-compartment terms.
* **GO:0005525 GTP binding** (IEA, InterPro IPR030381 `G_DYNAMIN_dom`):
  `MARK_AS_OVER_ANNOTATED`. The domain is genuinely there — I checked the motifs
  in Q86TD4-2: G1 `GPWSVGKS` at 100-107 (a canonical P-loop), G3 `DTPG` at 190-193,
  G4 `NKAD` at 255-258 — so the InterPro mapping is not a mis-assignment. But the
  protein is a signal-peptide-bearing, N-glycosylated **SR-lumenal** protein, and
  cytosolic GTP cannot reach the SR lumen; no one has ever tested nucleotide
  binding by sarcalumenin. The 2023 review calls these motifs "presumed"
  [PMID:36899851]. Retained as over-annotated rather than removed because the
  structural basis is real and a cytosolic pool cannot be formally excluded.
* **GO:0002115 store-operated calcium entry** (IBA, seeded by mouse Srl
  MGI:2146620): `MARK_AS_OVER_ANNOTATED`. The propagation itself is sound — the
  tree makes mouse a one-to-one ortholog at 96% identity sharing SRL's branch below
  the node — so the problem is the claim, not the transfer. Zhao et al. attribute
  the altered SOCE in sar⁻/⁻ muscle to compensatory MG29 upregulation
  [PMID:15998745]; sarcalumenin is a luminal buffer, not part of the STIM/ORAI
  machinery, so it does not perform any step of SOCE. Separately the PAINT node
  PTN008684100 sits at **Unikonts** (21 leaves in 20 species, including
  *Dictyostelium*), far deeper than a metazoan plasma-membrane process, and the
  single seed sits 9 steps below it. See `SRL-phylo.yaml`.

### `gene_model_issues`: yes, one entry, `OTHER` / `CONFIRMED`

The task asked me to check first whether UniProt or RefSeq already represents the
deletion allele as the displayed sequence, and whether that would make this *not* a
gene-model issue. They do not:

* UniProt's **displayed** sequence is the **short** form Q86TD4-2 (473 aa), which
  does not contain the exon at all, so the displayed sequence is silent on the
  question.
* RefSeq has **no** transcript for the long form, and MANE Select is the short form.
* Ensembl includes the exon only in NMD-biotype transcripts (486 aa) or via
  frame-sparing alternative donors (857/845 aa).
* UniProt Q86TD4-1 *does* encode the deletion-allele reading, but as a
  non-displayed, curator-inferred isoform, and the entry simultaneously flags its
  only long-form clone as frameshifted.

So the full-length protein is representable from the common human allele but is
absent from the reference-based gene models, and the one database that carries it
carries it on an undeclared non-reference haplotype. That is a real gene-model
problem and is recorded as such. It is not `TRUNCATED_GENE_MODEL` (no exon is
missing from the model) and not a fusion, split or wrong start — hence `OTHER`,
with the mechanism spelled out in the description.

### `residue_mappings`: not needed

No paper in this review numbers residues on a non-displayed isoform. The residue
numbers that matter (Asn294/Ser296 of the long form, the G-motif positions
100-107/190-193/255-258 of the short form) are stated against the sequence they
belong to in the finding text and in `SRL-bioinformatics/RESULTS.md`, and the two
long-form positions come from my own analysis rather than from a publication, so
there is no `as_reported` numbering to map.

### Source-record observations

* The 2023 review [PMID:36899851] states "SAR is a Ca2+-binding glycoprotein
  composed of 473 acidic amino acids with a molecular weight of 160 KDa (long
  isoform)". That is internally inconsistent and wrong: 473 aa is the **short**
  form; the long form is ~932 aa (~160 kDa by gel). Recorded in the reference's
  `reference_review` rather than as a `source_defects` entry, since that slot is
  for curated database text, not for errors in a published review.
* The two public records of the rabbit ortholog disagree about whether calcium ion
  binding is already annotated to it. The UniProt flat file for P13666 lists
  `DR GO; GO:0005509; F:calcium ion binding; IDA:FlyBase.`, but a QuickGO annotation
  search for P13666 returns only the sarcoplasmic reticulum locations (EXP, from
  PMID:2521635 and PMID:2762314), GO:0016529 (IDA) and an IEA GTP binding -- no
  GO:0005509 row at all. The "FlyBase" assigner on a rabbit annotation is itself odd.
  Which resource is stale cannot be determined from here, so the NEW GO:0005509 row
  cites the publication rather than the cross-reference, and no source defect is
  recorded.
* UniProt names the isoforms confusingly: isoform **"1"** has id **Q86TD4-2** and
  is the one displayed, while isoform **"2"** is **Q86TD4-1**. This is exactly the
  case CLAUDE.md warns about ("the displayed isoform is not always isoform 1").

## Should the project pages list this gene?

Not edited here — status pages are a separate PR. My recommendation:

* **`projects/GENE_MODEL_ERRORS.md` — yes.** This is an unusually clean worked
  example of a category that page does not yet cover: not a fused, split or
  truncated model, but a *reference-allele* model that cannot express a real,
  common protein isoform, where the three affected sites can be enumerated and the
  derived state demonstrated against the primate alignment. It is also a case where
  the right fix is upstream (RefSeq/Ensembl/MANE should represent the long form)
  rather than in this repository.
* **`projects/ISOFORMS.md` — yes.** The two forms differ in the single property the
  gene is named for: only the long form binds Ca²⁺ [PMID:2112542]. That is a
  textbook isoform-specific function, and the GO annotations as they stand do not
  distinguish the forms at all.
