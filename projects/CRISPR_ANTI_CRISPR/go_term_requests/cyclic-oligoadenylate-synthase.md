---
title: "GO term request: cyclic oligoadenylate synthase activity"
autolink_gene_symbols: false
---

# GO new term request (draft): cyclic oligoadenylate synthase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from two
identical drafts (`genes/STRTR/cas10`, `genes/THET8/cas10`). This is the request with the strongest
external hooks: the reactions are already in Rhea and already curated on three reviewed UniProt entries,
so creating the term with the Rhea xrefs annotates them through rhea2go with no further work at UniProt.

- **Label:** cyclic oligoadenylate synthase activity
- **Aspect:** molecular_function
- **Definition:** Catalysis of the polymerisation and cyclisation of ATP into a cyclic oligoadenylate with
  release of diphosphate, for example 4 ATP = cyclic tetraadenylate + 4 diphosphate, or 6 ATP = cyclic
  hexaadenylate + 6 diphosphate. The product is a closed ring of three to six adenosine 5'-monophosphate
  units joined by 3'-5' phosphodiester bonds, which acts as a second messenger. The activity resides in the
  Palm (GGDEF-like) domains of the Cas10/Csm1 subunit of type III CRISPR-Cas effector complexes, where it is
  licensed by binding of a target RNA complementary to the complex's CRISPR RNA.
- **Definition references:** PMID:28663439, PMID:28722012
- **Parent(s) (is_a):** GO:0016779 nucleotidyltransferase activity
- **Synonyms:** cOA synthase activity (EXACT); cyclic oligoadenylate synthetase activity (EXACT)
- **Cross-references:** RHEA:58276 (6 ATP = cyclic hexaadenylate + 6 diphosphate), RHEA:58280 (4 ATP =
  cyclic tetraadenylate + 4 diphosphate); EC:2.7.7.- (UniProt gives no full EC number);
  CHEBI:142456 (cyclic hexaadenylate(6-)), CHEBI:142457 (cyclic tetraadenylate(4-))
- **Example gene products:** UniProtKB:A0A0A7HFE1 (Cas10/Csm1, *Streptococcus thermophilus*; carries
  RHEA:58276 with `ECO:0000269|PubMed:28663439`); UniProtKB:E6LHV7 (Cas10, *Enterococcus italicus*;
  RHEA:58276 with `ECO:0000269|PubMed:28722012`); UniProtKB:Q53W19 (Cas10, *Thermus thermophilus* HB8;
  RHEA:58280)

## Why the term is needed

No GO molecular-function term describes synthesis of cyclic oligoadenylate (cA3–cA6) second messengers,
which is one of the two catalytic outputs of Cas10 and the step that makes type III CRISPR immunity a
two-tier, amplifying response. It is also the component that anti-CRISPR ring nucleases attack, so its
absence blocks both halves of the curation.

`GO:0001730` 2'-5'-oligoadenylate synthetase activity **must not be reused for it.** That term is defined
as "Catalysis of the reaction: ATP = pppA(2'p5'A)n oligomers. This reaction requires the binding of
double-stranded RNA", which is the metazoan interferon-induced OAS enzyme: its product is a linear
2'-5'-linked oligomer retaining a 5'-triphosphate, its trigger is free double-stranded RNA, and it sits
under `GO:0070566` adenylyltransferase activity. Cas10 makes a covalently closed ring of 3'-5'-linked AMP
units, releases diphosphate at every step, and is triggered by crRNA-guided recognition of a target RNA
inside a ribonucleoprotein complex. The chemistry, the product and the regulation all differ, and the
measured requirement for a free 3'-OH ribose on this very protein is the direct chemical counter-indication.

## Parentage

The natural placement is alongside the bacterial cyclic-dinucleotide synthases, which GO already
distinguishes at this granularity and places as children of `GO:0016779` nucleotidyltransferase activity:
`GO:0106408` diadenylate cyclase activity and `GO:0052621` diguanylate cyclase activity. This request is
the missing third member of that series.

## Rhea and rhea2go

Both reactions exist in Rhea and are unmapped to GO. In this repository's Rhea completeness analysis
(`projects/RHEA/completeness/unmapped_candidates.tsv`) RHEA:58276 is listed with two UniProt entries and
RHEA:58280 with one, both in the `E_noec` tier (no EC route to a GO term). Creating this term with both
reactions as xrefs therefore delivers the annotation to all three entries immediately — two of them on
experimental evidence and one on curator inference; see *Notes* for which is which.

## References

- PMID:28663439 — [source: PMID:28663439 "target RNA binding by the Csm effector complex of Streptococcus thermophilus triggers Cas10 to synthesize cyclic oligoadenylates"]
- PMID:28722012 — [source: PMID:28722012 "Upon target RNA binding by the interference complex, its Cas10 subunit converts ATP into a cyclic oligoadenylate product, which allosterically activates Csm6 by binding to its CRISPR-associated Rossmann fold (CARF) domain."]

## Drafted in

`genes/STRTR/cas10`, `genes/THET8/cas10` (both with the two Rhea reactions already recorded as
`proposed_mappings` with `skos:closeMatch`). Recorded as an `ONTOLOGY` knowledge gap with status `OPEN` in
`modules/crispr_cas_adaptive_immunity.yaml`.

## Notes

"Cyclic oligoadenylate synthase (EC 2.7.7.-)" is on both reviewed entries, so the proposed label matches
nomenclature the sequence database already uses — but it is an **`AltName`, not the `RecName`**, and GO
curators weigh the two differently, so the distinction is stated rather than glossed. On both A0A0A7HFE1 and
Q53W19 the `RecName` is "CRISPR system single-strand-specific deoxyribonuclease Cas10/Csm1 (subtype III-A)"
(EC 3.1.-.-), and the synthase name is an `AltName` carrying `ECO:0000305` — curator inference from
PubMed:28663439, and from PubMed:28722012 as well on Q53W19 — rather than `ECO:0000269` experimental
evidence.

The evidence behind the *reaction* splits the same way, and the request should say so plainly rather than
lean on the stronger entry: A0A0A7HFE1's RHEA:58276 carries `ECO:0000269|PubMed:28663439`, experimental, but
Q53W19's RHEA:58280 carries `ECO:0000305|PubMed:28663439, ECO:0000305|PubMed:28722012` — curator inference
from work on other organisms, not an assay on the *T. thermophilus* protein. E6LHV7's RHEA:58276 is
`ECO:0000269|PubMed:28722012` (as recorded above, from the UniProt REST API on 2026-12-22; this entry has no
gene review here). So of the three entries the term would reach through rhea2go, two rest on experimental
evidence and one on inference. That is a normal basis for a GO term — the activity is demonstrated, twice,
in two organisms — but it means the "annotates three entries immediately" claim should not be read as three
experimental annotations.

None of this weakens the request. UniProt's two-activity treatment is correct: Cas10 is a bifunctional
subunit, the ssDNase is the `RecName` activity, and this request is for the synthase half only. Rhea ids, equations, EC numbers
and the carrying entries were checked against the UniProt REST API and the local Rhea completeness table on
2026-12-22; the Rhea website itself was unreachable (Cloudflare challenge), so the equations quoted here come
from UniProt's `CC CATALYTIC ACTIVITY` lines and the local table rather than from Rhea directly.
