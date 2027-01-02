# Venezuelan equine encephalitis virus nonstructural polyprotein P1234 (nsP1–nsP4) — curation notes

UniProt: **P27282** (POLN_EEVVT), *Venezuelan equine encephalitis virus* (strain Trinidad donkey), NCBI taxon 11038. No UniProt gene name (polyprotein), so the folder is the accession `P27282` per CLAUDE.md. PE 1 (evidence at protein level). Length 2493 aa.

This is the alphavirus nonstructural polyprotein P1234, the single precursor of the four nonstructural replicase proteins nsP1–nsP4, released by the nsP2 protease. The GOA rows are spread across all four mature chains, so annotations are assigned to the relevant cleavage product via `functional_isoforms` (type CLEAVAGE_PRODUCT, mapped to the PRO_ chains) and each row's `reason` names the chain it belongs to.

Chains (from UniProt FT CHAIN):
- nsP1 — mRNA-capping enzyme, residues 1–535, `PRO_0000041208`
- nsP2 — protease + NTPase/RNA-triphosphatase/helicase, residues 536–1329, `PRO_0000041209`
- nsP3 — macrodomain ADP-ribosylhydrolase, residues 1330–1879, `PRO_0000041210` (nsP3' 1330–1886, `PRO_0000228772`)
- nsP4 — RNA-directed RNA polymerase, residues 1887–2493, `PRO_0000041211`

## The reaction being backed: nsP1 GTP N7-methyltransferase (RHEA:46948)

Alphavirus nsP1 caps viral mRNA by an unconventional two-step mechanism that is the mirror of the conventional eukaryotic order: it **first methylates free GTP at N7**, then transfers the resulting m7GMP onto the 5'-diphosphate RNA via a covalent m7GMP–nsP1 (histidine) intermediate. The first step, **GTP + S-adenosyl-L-methionine = N(7)-methyl-GTP + S-adenosyl-L-homocysteine (RHEA:46948)**, is a methyltransferase acting on **free GTP**, not on an RNA cap. The existing cap guanine-N7 methyltransferase term GO:0004482 describes methylation of the guanosine of an already-assembled cap on capped mRNA (RHEA:67008/11220), a mechanistically different reaction.

> UniProt P27282 CC CATALYTIC ACTIVITY (verbatim):
> "Reaction=GTP + S-adenosyl-L-methionine = N(7)-methyl-GTP + S-adenosyl-L-homocysteine; Xref=Rhea:RHEA:46948 ... Evidence={ECO:0000269|PubMed:26041283}"

Experimental support on VEEV nsP1 specifically (this backer was chosen because it carries ECO:0000269 for RHEA:46948, whereas Sindbis P03317, Semliki Forest P08411, CHIKV Q8JUX6/Q5XXP4 carry it only as ECO:0000250 by similarity to P27282):

- [source: PMID:26041283 "This enzyme harbors methyltransferase (MTase) and nsP1 guanylylation (GT) activities catalyzing the transfer of the methyl group from S-adenosylmethionine (AdoMet) to the N7 position of a GTP molecule followed by the formation of an m(7)GMP-nsP1 adduct."] — Li et al. 2015, J Virol; biochemical characterization of VEEV nsP1, the ECO:0000269 source for RHEA:46948.
- [source: PMID:26041283 "The MTase and GT reaction activities were followed using a nonhydrolyzable GTP (GIDP) substrate and an original Western blot assay using anti-m3G/m(7)G-cap monoclonal antibody, respectively."]

Direction: UniProt lists RHEA:46948 without a PhysiologicalDirection override, so the default written direction (GTP + SAM = N7-methyl-GTP + SAH) is used for the proposed definition, matching the exactMatch target.

## Gap check (go-ontology master snapshot)

Snapshot: `/tmp/.../go-edit.obo`, read-only copy of origin/master **1fa35227b (2026-12-08)**.

| Query | Hits | Interpretation |
|---|---|---|
| `grep -c "RHEA:46948"` | 0 | no GO term carries this reaction |
| `grep -i "GTP N7\|N7-methyltransferase\|N(7)-methyltransferase"` | 0 | no GTP-N7-MTase term by name |
| `grep -i "guanine-N7"` | several (cap/tRNA/rRNA/internal mRNA guanine-N7 MTases) | all act on RNA, none on free GTP |
| POSITIVE CONTROL `grep "id: GO:0004482"` | 1 (mRNA 5'-cap (guanine-N7-)-methyltransferase activity) | query mechanism works; this is the cap, not free-GTP, MTase |
| broader term `grep "id: GO:0008170"` | 1 (N-methyltransferase activity) | the SSSOM-designated broad parent exists |

Snapshot ancestry check: GO:0004482 (cap-N7-MTase) `is_a GO:0008170 N-methyltransferase activity`; GO:0008170 `is_a GO:0008168 methyltransferase activity`. So the proposed GTP-N7-MTase term sits as a sibling of GO:0004482 directly under GO:0008170, beside the existing per-substrate N7 methyltransferases.

Conclusion: **no GO MF term exists for GTP N7-methyltransferase (free GTP, RHEA:46948)**, confirming the `sssom:NoTermFound` row in `projects/RHEA/rhea2go.sssom.yaml` (lines 2800-2813). GO:0004482 is NOT a substitute (acts on capped RNA).

## Proposed new term

**GTP N7-methyltransferase activity** (SSSOM proposed name).
- Definition (direction of RHEA:46948): Catalysis of the reaction: GTP + S-adenosyl-L-methionine = N(7)-methyl-GTP + S-adenosyl-L-homocysteine. Methylation of the N7 position of the guanine of free GTP, using S-adenosyl-L-methionine as the methyl donor (as in the first step of the alphavirus nsP1 capping pathway), distinct from cap guanine-N7 methylation of RNA (GO:0004482).
- exactMatch RHEA:46948; proposed_parent **GO:0008170 N-methyltransferase activity** (verified sibling of GO:0004482 in snapshot). broadMatch GO:0008170 is also staged in the SSSOM.

## Other nsP1 capping reactions (context, not proposed)

The full nsP1 capping cycle involves two further reactions already in UniProt: the guanylylation step (N7-methyl-GTP + protein-His = covalent m7GMP-His adduct + PPi, RHEA:54792) and the m7GMP transfer onto 5'-diphospho-RNA (RHEA:54800). These form the covalent-intermediate guanylyltransferase activity; the generic nucleotidyltransferase keyword row (GO:0016779) reflects it. Only RHEA:46948 is a staged NoTermFound mapping in this batch, so only the GTP-N7-MTase term is proposed here; the capping process as a whole is annotated GO:0006370.

## Annotation review summary (47 rows across 4 chains)

Key molecular-function decisions:
- **GO:0008168 methyltransferase activity** (IEA, KW-0489): MODIFY → proposed NTR "GTP N7-methyltransferase activity". Generic MTase keyword; nsP1's experimentally demonstrated MTase reaction (RHEA:46948) has no GO term. GO:0008168 is a true ancestor of the proposed N-methyltransferase-branch term, so this is a clean refinement. (nsP1 chain.)
- **GO:0008174 mRNA methyltransferase activity** (IEA, InterPro:IPR002588 Alphavirus-like MT domain, GO_REF:0000002): MODIFY → proposed NTR + `source_defects`. nsP1 methylates **free GTP**, not mRNA, so "mRNA methyltransferase activity" is a wrong-substrate term produced by the IPR002588→GO:0008174 InterPro2GO mapping. Verified the mapping in `rules/arba/_interpro2go.txt`: `InterPro:IPR002588 Alphavirus-like methyltransferase domain > GO:mRNA methyltransferase activity ; GO:0008174`. Recorded as a source_defect (resource INTERPRO) with the proposed GTP-N7-MTase as the corrected value. (nsP1 chain.)
- **GO:0016779 nucleotidyltransferase activity** (IEA, KW-0548): KEEP_AS_NON_CORE. Reflects the nsP1 guanylyltransferase (covalent m7GMP transfer) and the nsP4 RdRp. The nsP1 guanylyltransferase reactions (RHEA:54792/54800) are not part of this RHEA-backing batch, so this generic row is kept as non-core rather than refined.
- **GO:0006351 DNA-templated transcription** (IEA, InterPro:IPR001788, GO_REF:0000002): REMOVE + `source_defects`. A positive-strand-RNA-virus RdRp performs RNA-templated, not DNA-templated, transcription. The IPR001788→GO:0006351 InterPro2GO mapping (verified in `_interpro2go.txt`: `InterPro:IPR001788 RNA-dependent RNA polymerase, alsuviricetes > GO:DNA-templated transcription ; GO:0006351`) is biologically wrong for a viral RdRp. No prior genes/ review faulted this specific mapping (grep).
- **nsP2 activities** — GO:0003724 RNA helicase, GO:0004386 helicase, GO:0016887 ATP hydrolysis, GO:0017111 ribonucleoside-triphosphate phosphatase, GO:0140818 mRNA 5'-triphosphate monophosphatase, GO:0008233/GO:0008234 peptidase/cysteine-type peptidase, GO:0006508 proteolysis: kept (ACCEPT / KEEP_AS_NON_CORE) per UniProt FUNCTION for nsP2; these are correct and left as they are.
- **nsP3** — GO:0140293 ADP-ribosylglutamate-[protein] hydrolase activity (RHEA:58248): ACCEPT (macrodomain de-MARylation, experimentally shown PubMed:27440879, PubMed:28150709).
- **nsP4** — GO:0003968 RdRp, GO:1990817 poly(A) RNA polymerase, GO:0039694 viral RNA genome replication: ACCEPT.
- Generic/root rows (GO:0003824 catalytic, GO:0016740 transferase, GO:0016787 hydrolase, GO:0000166 nucleotide binding, GO:0006396 RNA processing, GO:0006397 mRNA processing, GO:0016556 mRNA modification): TOO_GENERAL where a more specific asserted term entails them, else KEEP_AS_NON_CORE.

Localization rows (host cytoplasmic vesicle membrane, host cytoplasm, host nucleus, host plasma membrane, host filopodium) kept per the per-chain SUBCELLULAR LOCATION blocks; the host-nucleus/cytoplasm shuttling of nsP2 is experimentally supported (PubMed:17652399).

## Related reviews / consistency

- `genes/SINDV/P03316` is the Sindbis **structural** polyprotein (capsid/E proteins), a different protein; it uses the same `functional_isoforms`/CLEAVAGE_PRODUCT pattern I follow here. The Sindbis **nonstructural** polyprotein P03317 is the direct ortholog of P27282 but is not reviewed in the repo. No existing repo review proposes a GTP-N7-MTase or PRNTase term (grep of genes/ and modules/). The VSV L review in this same batch (`genes/VSIVA/L`) proposes the distinct PRNTase term (RHEA:65436); the two capping mechanisms are kept separate as the SSSOM and UniProt do.

## Provenance / caveats

- Deep research: perplexity unavailable; `--provider asta` succeeded (`P27282-deep-research-asta.md`, corpus retrieval). Primary evidence taken from UniProt and cached abstracts (PubMed:26041283 full text not available from PMC: `full_text_available: false`).

## Revision 2026-12-15 (review-bot follow-up)

- GO:0016779 nucleotidyltransferase activity (KW-0548): changed KEEP_AS_NON_CORE -> TOO_GENERAL. The accepted nsP4 RdRp (GO:0003968) is a descendant of GO:0016779 and entails it; the scope point about the term-less nsP1 guanylyltransferase (RHEA:54792/54800) is kept in the reason and raised as a suggested_questions entry. This aligns with the sibling VSV L review, which MODIFYs its own GO:0016779 to the PRNTase NTR (different reason: L's PRNTase has no GO term, whereas P27282's second nucleotidyltransferase activity, the guanylyltransferase, also has no term but is not part of this RHEA-backing batch).
- Added two core_functions matching the ACCEPTed nsP2 and nsP3 rows: nsP2 RNA helicase/NTPase/RTPase (GO:0003724, directly_involved_in GO:0039694) and nsP3 macrodomain ADP-ribosylglutamate hydrolase (GO:0140293, directly_involved_in GO:0039694). Fetched and cited PubMed:27440879 and PubMed:28150709 (the ECO:0000269 sources for RHEA:58248).
- Added row-level review.supported_by to the two MODIFY rows (GO:0008168, GO:0008174) with the UniProt RHEA:46948 Reaction= quote and the PubMed:26041283 quote.
- Optional GO:0062105/GO:0004483 suggestion: not acted on (per instruction). The GO:0062105 RNA 2'-O-MTase row is on the VSV L review, not this one, so it does not apply here.
