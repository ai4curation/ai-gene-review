# CHK1 (YBR274W, P38147) — curation notes

Saccharomyces cerevisiae Chk1. Reviewed for the yeast DNA-repair / chromatin queue
(`projects/YEAST_DNA_REPAIR_CHROMATIN.md`, checkpoint arm: RAD9, CHK1, DUN1).

No provider deep-research file could be generated in this environment: only the
`claude_code` provider was wired up and `just deep-research yeast CHK1 --provider perplexity`
failed with `Provider 'perplexity' not available`. The SGD curated gene description was
fetched (`CHK1-deep-research-sgd.md`). These notes therefore carry the literature work,
with inline provenance.

## Summary of what the gene does

Chk1 is one of the two effector kinases of the budding-yeast DNA damage checkpoint. The
sensor kinase Mec1 (ATR) signals through the Rad9 adaptor, which activates **two parallel
effector branches**: Rad53 (Chk2) and Chk1
[source: PMID:12947083 "Following the detection of DNA damage, the checkpoint signal is transduced via the Mec1 kinase, which in turn activates two kinases, Rad53 and Chk1 that act in parallel pathways to bring about the cell cycle arrest."].
Rad9 uses separable domains for the two branches; its N-terminal **Chk1 activation domain
(CAD)** is specifically required for Chk1
[source: PMID:14709724 "We show here that the N-terminus of Rad9 is specifically important for phosphorylation and activation of the Chk1 kinase but not for the phosphorylation and activation of the Rad53 kinase."].

The characterised Chk1 substrate is **Pds1 (securin)**, the anaphase inhibitor
[source: PMID:12947083 "The target of Chk1 is Pds1, an inhibitor of anaphase initiation whose degradation is a prerequisite for mitotic progression."].
Chk1 phosphorylates Pds1 at multiple sites after damage
[source: PMID:11390356 "Here, we show that Pds1 is phosphorylated at multiple sites in vivo in response to DNA damage by Chk1."],
and that phosphorylation blocks APC/C(Cdc20)-dependent ubiquitination of Pds1, so securin
persists and anaphase is not entered
[source: PMID:12947083 "the Rad53 pathway inhibits the Pds1-Cdc20 interaction whereas Chk1-dependent phosphorylation of Pds1 inhibits the ubiquitination reaction itself"].
Wang et al. call this the key function of the kinase
[source: PMID:11390356 "Our results indicate that phosphorylation of Pds1 by Chk1 is the key function of Chk1 required to prevent anaphase entry."].
Pds1 dephosphorylation after repair contributes to recovery
[source: PMID:12947083 "once the DNA damage is repaired, Pds1 dephosphorylation is involved in the recovery from the checkpoint induced cell cycle arrest"].

## The mechanism is *not* the fission-yeast / mammalian one

This is the single most important point for annotation. In *S. pombe* and mammals Chk1
arrests the cell cycle at the **G2/M transition** by maintaining inhibitory Cdk
phosphorylation (Wee1/Cdc25 on Cdc2 Tyr15)
[source: PMID:10550056 "In fission yeast and mammals, mitotic arrest in response to DNA damage requires inhibitory Cdk phosphorylation regulated by Chk1."].
Budding yeast does not use that mechanism
[source: PMID:10660074 "In this organism, G2/M arrest following DNA damage is considered to be independent of tyrosine phosphorylation of the Cdc2 homologue Cdc28."],
and Chk1 instead acts on securin abundance
[source: PMID:10550056 "This study indicates that Chk1 is required for function of the DNA damage checkpoint in Saccharomyces cerevisiae but acts through a distinct mechanism maintaining the abundance of Pds1, an anaphase inhibitor."].
The Chk1-dependent delay is detectable in cells already arrested in M phase with nocodazole
[source: PMID:10660074 "The fact that such an effect remains detectable in cells synchronized with the microtubule inhibitor nocodazole prior to gamma irradiation implies the existence of a CHK1-dependent checkpoint in M phase."],
and epistasis places Chk1 in the Pds1 branch
[source: PMID:10660074 "We conclude from epistasis analysis that Chk1 participates in the Pds1-dependent subpathway of M-phase arrest."].

Consequence: the IBA row `GO:0007095` *mitotic G2 DNA damage checkpoint signaling*,
propagated from *S. pombe* chk1, carries the fission-yeast mechanism with it. The parent
`GO:0044773` *mitotic DNA damage checkpoint signaling* is the right level for *S.
cerevisiae*, and *S. pombe* chk1 itself already carries `GO:0044773` (IGI PMID:12186947,
IMP PMID:24006488, QuickGO, checked 2026-12-05), so the generalisation does not lose
anything the ortholog asserts.

## Parallel branches and division of labour with Rad53

Chk1 and Rad53 converge on blocking anaphase but by different routes
[source: PMID:10550056 "These results support a model in which Chk1 and Rad53 function in parallel through Pds1 and Cdc5, respectively, to prevent anaphase entry and mitotic exit after DNA damage."].
Because the branches are redundant, `chk1` single mutants are only mildly damage-sensitive
[source: PMID:10550056 "Unlike other checkpoint mutants, chk1 mutants were only mildly sensitive to DNA damage, indicating that checkpoint functions besides cell cycle arrest influence damage sensitivity."]
and colony survival is near normal
[source: PMID:10660074 "In spite of the partial checkpoint defect of the chk1 mutant, the survival of colony-forming cells is not notably decreased following UV and gamma irradiation."].
Redundancy also explains the replication-fork result: Chk1 only becomes visible as a
fork-stabilising kinase when Rad53 is gone
[source: PMID:18593882 "Finally, our analysis indicates that a second downstream effector kinase, Chk1, can stabilize replication forks in the absence of Rad53."].
That is a backup role, not the core function.

## Chk1 has targets beyond Pds1

Triple-mutant analysis shows the arrest is not fully explained by securin
[source: PMID:17586685 "This delay is eliminated only in the triple mutant chk1Delta rad53Delta pds1Delta, suggesting that Rad53 and Chk1 control targets other than the stability of securin in enforcing checkpoint-mediated cell cycle arrest."],
and `chk1` cells arrested at G2/M show inappropriate nuclear movements
[source: PMID:17586685 "The G(2)/M arrest in rad53Delta and chk1Delta revealed a unique cytoplasmic phenotype in which there are frequent dynein-dependent excursions of the nucleus through the bud neck, without entering anaphase."].
The unknown non-Pds1 substrates are a genuine biological gap.

## Localisation

UniProt gives Nucleus only, and by similarity (`CC SUBCELLULAR LOCATION: Nucleus
{ECO:0000250}`) — i.e. there is no direct *S. cerevisiae* localisation evidence in the
record. The GOA nucleus rows are an IPI with Pds1 (PMID:11390356), the UniProt SubCell
IEA, and an IBA in which *S. cerevisiae* CHK1 is itself one of the seeds. The checkpoint
signal that produces the arrest is nuclear
[source: PMID:17586685 "The checkpoint signal leading to G(2)/M arrest was previously shown to be nuclear-limited."].

The `GO:0005737` cytoplasm and `GO:0035861` site-of-double-strand-break IBA rows both come
from PAINT node PTN002389494 (Opisthokonts) seeded only by *S. pombe* chk1. Checked what
the seed rests on (QuickGO, 2026-12-05): pombe chk1 has its own **IDA** for
`GO:0035861` (PMID:22792081) and **IDA/HDA** for `GO:0005737` plus `GO:0005829` cytosol
(PMID:11553781, PMID:16823372). The IBD is therefore well grounded in the donor; there is
simply no *S. cerevisiae* observation either way. Both rows are kept as non-core rather
than challenged — the tree makes pombe chk1 a one-to-one ortholog of CHK1
(`CHK1-phylo.yaml`) — but neither is used as a core location, and cytoplasm is in any case
uninformative in a eukaryote (`projects/CYTOPLASM.md`).

## Generic binding row

The `GO:0005515` IPI with Cdc14 (UniProtKB:Q00684) comes from the global AP-MS
kinase/phosphatase interaction survey
[source: PMID:20489023 "We identified a kinase and phosphatase interaction (KPI) network of 1844 interactions in budding yeast by mass spectrometric analysis of protein complexes."].
Bare `protein binding` is uninformative and is removed under the project's
protein-binding policy. The interaction itself is interesting — Cdc14 is the phosphatase
that drives mitotic exit, and Chk1-branch signalling restrains mitotic exit — so it is
carried into `suggested_questions` rather than discarded.

Liu et al. also reported two-hybrid partners
[source: PMID:10660074 "In two-hybrid screens, we identified a heme-binding stress protein (encoded by the yeast ORF YNL234W), a protein involved in genomic silencing (Sas3) and Chk1 itself as interacting partners of Chk1."];
none of these is in GOA for CHK1 and none has been followed up functionally, so nothing is
proposed from them.

## Sequence and family

527 aa; protein kinase domain 15–281 with the catalytic proton acceptor at Asp142 and the
ATP site at 21–29/45 (UniProt FT, PROSITE-ProRule). PANTHER places it in PTHR43895
(CaMKK-related), subfamily PTHR43895:SF32 "SERINE_THREONINE-PROTEIN KINASE CHK1"; UniProt
assigns it to the CAMK Ser/Thr kinase family, NIM1 subfamily. The yeast paralog in the
`GO:0004674` IBA seed list, SGD:S000003147, is TOS3 (an Snf1-activating kinase), i.e. a
family-level kinase seed, not a checkpoint seed — consistent with that IBD sitting at the
family root PTN008686316 and asserting only kinase activity.

## Annotation decisions (see the review file for the full reasons)

- `GO:0004674` ser/thr kinase activity (IDA, IBA, EC-IEA) — ACCEPT; core.
- `GO:0004672` protein kinase activity (IEA, InterPro IPR008271) — MODIFY to `GO:0004674`;
  IPR008271 *is* the Ser/Thr kinase active-site signature, so this row's own evidence
  reaches the specific term the gene already carries.
- `GO:0106310` protein serine kinase activity (Rhea IEA) — ACCEPT; the serine half of the
  curated EC 2.7.11.1 reaction pair. Which Pds1 residues Chk1 phosphorylates is not
  resolvable from the cached (abstract-only) records.
- `GO:0005524` ATP binding — ACCEPT; UniProt BINDING features.
- `GO:0005515` protein binding (IPI, Cdc14) — REMOVE; protein-binding policy.
- `GO:0005634` nucleus (IPI, IBA, SubCell IEA) — ACCEPT; core location.
- `GO:0005737` cytoplasm (IBA) — KEEP_AS_NON_CORE.
- `GO:0035861` site of double-strand break (IBA) — KEEP_AS_NON_CORE.
- `GO:0000077` DNA damage checkpoint signaling (IDA, IMP) — MODIFY to `GO:0044773`
  (GO:0000075 itself instructs curators to designate mitotic or meiotic).
- `GO:0007095` mitotic G2 DNA damage checkpoint signaling (IBA) — MODIFY to `GO:0044773`;
  mechanism mismatch, see above.
- `GO:0031297` replication fork processing (IGI ×2, with EXO1 and RAD53) —
  KEEP_AS_NON_CORE; a backup role seen only in `rad53` mutants. Note that the term that
  would actually fit "stabilize replication forks", `GO:0048478` replication fork
  protection, was **obsoleted** ("This term is obsoleted because it represents a phenotype
  and was unclearly defined", OLS, checked 2026-12-05), so no replacement is proposed and
  `GO:0031297` is the closest live term.
- `GO:0045841` negative regulation of mitotic metaphase/anaphase transition — proposed NEW.

### Comparator check for the NEW row

Per `CLAUDE.md`, before proposing a process term: the entity that performs the step is
Chk1 itself (it phosphorylates securin; nothing else does this), and `GO:0045841`'s
definition names exactly the APC/C(Cdc20)–securin axis that the phosphorylation blocks.
QuickGO (2026-12-05), queried by term id: `GO:0045841` has 662 annotations, 10 with
experimental evidence, carried by APC/C inhibitors and SAC components in the same role
class (pombe mad2/mad3, human FBXO5/Emi1, USP44, mouse Rad21). Zero in *S. cerevisiae*,
including on PDS1 itself. The control query (`GO:0000077`, taxon 559292) returned 50 hits,
so the query shape does return positives and the zero is real rather than a malformed
filter. `GO:0045841` is neither an ancestor nor a descendant of `GO:0044773`/`GO:0000077`
(QuickGO ancestors, checked), so the row adds coverage rather than redundancy. There is no
GO-CAM for CHK1 (`gocams/index.tsv` has no P38147/CHK1 row).
