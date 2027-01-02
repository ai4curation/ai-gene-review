# ceh-30 (worm, UniProtKB:Q22909) — Research & Curation Notes

## Identity and sign check versus tra-1
- *C. elegans* `ceh-30` (`WB:WBGene00000451`, ORF `C33D12.7`, 237 aa) encodes a BarH homeodomain transcription factor required for survival of the male-specific CEM sensory neurons [source: PMID:18056428 "the Caenorhabditis elegans Bar homeodomain transcription factor CEH-30 is required for the sexually dimorphic survival of the male-specific CEM (cephalic male) sensory neurons"].
- Two opposite signs must not be conflated. Upstream: TRA-1A represses `ceh-30` transcription in hermaphrodites, causing CEM death [source: PMID:18056428 "the cell-type-specific anti-apoptotic gene ceh-30 is transcriptionally repressed by the TRA-1 transcription factor, the terminal regulator of sexual identity in C. elegans, to cause hermaphrodite-specific CEM death"]. Downstream: CEH-30 itself is anti-apoptotic in males, i.e. negative regulation of apoptotic process, acting independently of `egl-1` and `ced-9` [source: PMID:18056428 "ceh-30 acts within the CEM neurons to promote their survival independently of both egl-1 and ced-9"]. This is consistent with the tra-1 review, where TRA-1 promotes CEM death by repressing `ceh-30` while preventing HSN death by repressing `egl-1`.

## Mechanism
- Peden et al. 2007: loss of `ceh-30` causes ectopic CEM death in males [source: PMID:18056429 "Loss-of-function mutations in ceh-30 cause the ectopic death of male-specific CEM neurons"]; TRA-1A and UNC-86 bind cis-elements in the `ceh-30` second intron; and the CEH-30 N-terminal eh1/FIL domain, not its homeodomain, is critical for death inhibition because it recruits UNC-37/Groucho [source: PMID:18056429 "the N terminus of CEH-30 but not its homeodomain is critical for CEH-30's cell death inhibitory activity in CEMs and contains a conserved eh1/FIL domain that is important for the recruitment of the general transcriptional repressor UNC-37/Groucho"].
- Hence: unsigned IBA regulation-of-transcription row MODIFY to negative regulation of transcription by RNA polymerase II (`GO:0000122`); NEW transcription corepressor activity (`GO:0003714`, IPI); generic DNA binding and regulation-of-DNA-templated-transcription IEA rows TOO_GENERAL. The regulatory-region DNA-binding IBA row is ACCEPT as conserved BarH function, with the caveat that direct worm target sites are unknown and the homeodomain is dispensable for CEM protection specifically.
- No bare protein-binding row was seeded; none needed removal. No cytoplasm row; nucleus is the only location and is core.

## WormBase description
- `ceh-30-deep-research-wormbase.md` is accurate (BarH1-like, key regulator of sex-specific apoptosis, TRA-1A/UNC-86 control) and recorded VERIFIED; it omits UNC-37/Groucho recruitment, `egl-1`/`ced-9` independence, CEM specificity and homeodomain dispensability, but makes no wrong claim found here, so no source defect.

## Open / incomplete
- Direct CEH-30/UNC-37 target genes in CEM neurons are unknown; whether another DNA-binding partner tethers the repressosome (given homeodomain dispensability) is open.
- PANTHER phylo not run: `.cache/panther_release` is absent in this shared checkout and was not re-downloaded. No IBA row is REMOVE/MARK_AS_OVER_ANNOTATED, so validation has no tree-evidence warning, but the IBA ACCEPT/MODIFY calls have not had tree placement, seeds or self-seeding inspected; run `just phylo worm ceh-30` before finalizing.
- GOA file has 13 rows including a duplicated nucleus IDA row (PMID:18056428); fetch seeded 12 annotations, so the duplicate is not separately reviewed.

## Phylo update 2026-12-31
- PANTHER 19.0 cache restored and `just phylo worm ceh-30` run; `ceh-30-phylo.yaml` added (PAINT family PTHR24330, 4 IBA rows; UniProt DR PANTHER is PTHR24333, a family-split difference). GO:0000977 single human BARHL2 seed 14 steps below Eukaryota node, ceh-30 outside seed clade: ACCEPT rests on homeodomain capability/homolog substitution, not node depth, and says so. GO:0006357 seeds inside Bilateria clade, unsigned transfer, negative sign from Groucho evidence. GO:0005634 self-seeded. Verdicts unchanged.
