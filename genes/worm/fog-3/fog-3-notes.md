# fog-3 (worm, UniProtKB:G5EDX7) — Research & Curation Notes

## Identity and upstream regulation
- *C. elegans* `fog-3` (`WB:WBGene00001483`, ORF `C03C11.2`, 263 aa, unreviewed TrEMBL entry) encodes the single worm Tob/BTG-family protein. It is a terminal germline sex-determination regulator: loss feminizes the germ line in both sexes [source: PMID:7713418 "fog-3 is absolutely required for spermatogenesis and acts at the end of the regulatory hierarchy controlling sex determination for the germ line"].
- Sign check versus tra-1: TRA-1A represses `fog-3` transcription in hermaphrodites [source: PMID:10862749 "fog-3, which is required for germ cells to become sperm rather than oocytes, is a target of TRA-1A"]. FOG-3 itself is not a transcription factor; it acts downstream, post-transcriptionally.

## Mechanism (the core correction)
- FOG-1 (CPEB) and FOG-3 associate with largely oogenic mRNAs and colocalize in puncta at the nuclear periphery [source: PMID:26564160 "Myc::FOG-1 colocalized with FOG-3::FLAG in puncta at the nuclear periphery"]; the model is repression of oogenic transcripts to promote sperm fate [source: PMID:26564160 "we propose a model in which FOG-1 and FOG-3 work in a complex to repress oogenic transcripts and thereby promote the sperm fate"].
- Aoki et al. 2018: FOG-3 dimers/multimers bind directly to nearly 1,000 RNAs, mostly 3' UTRs of oogenic mRNAs [source: PMID:29949762 "FOG-3 binds directly to nearly 1,000 RNAs in nematode spermatogenic germ cells. Most binding is to the 3' UTR, and most targets (94%) are oogenic mRNAs"], and tethered FOG-3 represses a reporter [source: PMID:29949762 "When tethered to a reporter mRNA, FOG-3 represses its expression"]. This makes the MF ND row stale and contradicts the IBA transcription-corepressor row propagated from vertebrate Tob.
- Localization is predominantly cytoplasmic in both sexes [source: PMID:21571637 "FOG-3 is predominantly cytoplasmic in both XX and XO animals"], with ERK phosphorylation regulating initiation versus maintenance of sperm fate. Hence cytosol (NEW) + nuclear periphery as core locations; both cytoplasm rows TOO_GENERAL; nucleus IBA kept only as non-core nuclear-periphery context.

## Sign-inverted row
- `GO:0060282` positive regulation of oocyte development (IGI, PMID:25261697) inverts the sign: FOG-3 directs sperm fate at the expense of oogenesis [source: PMID:21571637 "FOG-3, the single Caenorhabditis elegans Tob/BTG protein, directs germ cells to adopt the sperm fate at the expense of oogenesis"]. In the cited study it is `rnp-1`, not `fog-3`, that promotes oocyte development; removing `fog-3` permits (tiny, underdeveloped) oocytes. Marked REMOVE.
- The same paper's spermatogenesis IGI row is ACCEPT: `fog-3` is required for spermatogenesis [source: PMID:25261697 "fog-3 is one of the most downstream genes in the germline sex-determination pathway and is required for spermatogenesis"].

## WormBase description
- `fog-3-deep-research-wormbase.md` is accurate on genetics/TRA-1A control but outdated on mechanism (vertebrate growth-control framing, no mRNA binding/repression, FOG-1 complex, multimerization or phosphorylation). Recorded as DISPUTED with an OUTDATED_STATEMENT source defect in the review.

## Open / incomplete
- PANTHER phylo not run: `.cache/panther_release` is absent in this shared checkout and was not re-downloaded. The `GO:0003714` IBA REMOVE therefore carries a `missing_tree_evidence` warning; run `just phylo worm fog-3` and quote the row summary (checking seeds/self-seeding and whether the node carries both signs) before finalizing.
- Whether repression is via deadenylation/decay, translational repression, or both in vivo, and which effectors the multimer recruits, is unresolved.

## Phylo update 2026-12-31
- PANTHER 19.0 cache restored and `just phylo worm fog-3` run; `fog-3-phylo.yaml` added (PTHR17537, 4 IBA rows). GO:0003714 single mouse seed MGI:1349721 sits 11 steps below the Bilateria family root, fog-3 not self-seeded and outside the seed clade; REMOVE retained, classification now over-deep node/family term-scoping rather than provisional. GO:0010468 MODIFY summary also quoted (vertebrate-only seeds, fog-3 outside clade; sign from worm evidence). Nucleus/cytoplasm rows are self-seeded. No both-signs IBA conflict. Verdicts unchanged.
