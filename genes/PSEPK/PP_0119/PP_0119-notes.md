# PP_0119 / Q88RL0 evidence review

## 2026-12-23

Seeded with `just fetch-gene PSEPK PP_0119 --uniprot-id Q88RL0`; accession Q88RL0 and taxon NCBITaxon:160488 were checked before research. The downloaded UniProt name is `fur`, but the existing census and [RegPrecise Zur regulon 16067](https://regprecise.lbl.gov/regulon.jsp?regulon_id=16067) associate PP_0119 with Zur. The iron-responsive Fur at PP_4730/Q88DT9 is a separate protein. Keep the locus-based directory while assessing the identity and specificity evidence.

RegPrecise explicitly gives PP0119 as the TF locus, zinc as the inferred effector and repressor as the mode. Its regulated-operon table places PP0118 (znuC) and PP0117 (znuB) with PP0119, and PP0120 (znuA) in a separate predicted unit. These are comparative-genomics inferences, not direct binding measurements. The source reports a predicted regulon; its target membership must not be represented as experimental occupancy.

The initial literature searches used `"Pseudomonas putida" "PP_0119" Zur`, `"PP_0119" "Zur"`, `"Pseudomonas putida" "Zur" mutant` and `"Q88RL0" zinc`. They located the RegPrecise model, the PRECISE321/iModulon study (DOI:10.1016/j.ymben.2022.04.004), and comparative-genome literature (PMC3056050). These are leads for assessment, not a claim that a systematic search is complete. Coexpression and motif enrichment in PRECISE321 do not by themselves prove direct target regulation or metal binding.

Missing provider research was started with the OpenScientist project wrapper, an explicit `--alias PP_0119`, and the full 7200-second provider allowance. The first invocation stopped before provider research because the sparse checkout lacked the tracked prompt template; after restoring `templates/`, generation was retried. No existing provider output was overwritten. Publication caching found no PMID references in the initial GOA seed. FEBA lookup for Putida/PP_0119 was unavailable and wrote no fitness artifact.

The nine seeded annotations remain pending until evidence synthesis and annotation-reviewer consultation are complete.

### Primary-source scope check

Lim et al. 2022 [PMID:35489688](https://doi.org/10.1016/j.ymben.2022.04.004), section 2.2 and Fig. 2e-h, was read in the [publisher PDF mirrored by DTU](https://backend.orbit.dtu.dk/ws/files/298016995/1_s2.0_S1096717622000635_main.pdf). The study assigns the Zur iModulon to PP_0119 and infers additional targets from coexpression plus motif enrichment. Its phrase “seven newly predicted target genes” describes the added motif-supported set. The proposed iron-transporter operon does not establish direct iron sensing by Zur. Motif similarity to P. protegens Pf-5 is not a native KT2440 binding experiment. No experimental regulatory sidecar is created from these predictions.

The comparative-genomics review [PMID:20796030](https://doi.org/10.1111/j.1574-6976.2010.00249.x), retained full-text table, maps the zinc-transport repressor to KT2440 locus 0119. The unreviewed UniProt record's ferric-uptake name is therefore recorded as a naming conflict, not used as proof of iron specificity. Its independently inferred zinc cofactor signature supports zinc binding; exact stoichiometry and structural versus regulatory sites remain unresolved in KT2440.

Verified source-model fields from [RegPrecise regulon 16067](https://regprecise.lbl.gov/regulon.jsp?regulon_id=16067), checked 2026-12-23: TF locus PP0119; regulator Zur; effector Zn2+; mode repressor; biological process zinc homeostasis. This is a comparative-genomics model. The assignment supports a putative zinc-responsive repressor, not a claim that its proposed operators were experimentally occupied.

### Secondary-metabolite annotation adjudication

Independent annotation-reviewer consultation identified both P. aeruginosa Fur/Q03456 and Np20/Zur/Q9HT74 among the PTHR33202 GO:1900376 seeds. The cached primary Discussion in [PMID:12426334](https://doi.org/10.1128/JB.184.23.6472-6480.2002) describes pleiotropic np20 mutant effects on pyocyanin and quorum-sensing transcription. This is not a simple Fur/Zur name mix-up. It does not establish conservation of the secondary-metabolite output in KT2440; the transferred pathway row is MARK_AS_OVER_ANNOTATED. No wrong-gene source defect or replacement with siderophore regulation is asserted. All nine original annotation payloads are preserved.

## 2026-12-23 — PR review follow-up

The original OpenScientist client handle was no longer present. A fresh authenticated status query for job 60bbee0d-403f-4ce7-92ba-089aba65e896 returned terminal `cancelled` on 2026-12-23 at approximately 23:04 UTC, and no provider report exists in the gene directory. No provider output was overwritten or fabricated, and no duplicate job was launched. The review is completed from the separately inspected primary and comparative sources, with acquisition limitations retained.

The Q88RL0 DE/GN naming conflict is now exported as two PROBABLE/CHECK UniProt source-text queries under the UniProt reference review, rather than asserted as a confirmed wrong-gene transfer. The C114XXC117-X36-C154XXC157 motif supports a structural zinc site but is not alone a Zur-specific diagnostic. The biological description is separated from these source-provenance questions.
