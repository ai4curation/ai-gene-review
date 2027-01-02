# cfr notes

## 2026-06-13 AMR GO-gap review

Selected because Cfr illustrates a subtle but important specificity gap: the existing GO parent captures rRNA adenine methyltransferase activity, but the resistance-conferring Cfr activity is A2503 C8 methylation, not the RlmN-like C2 activity. UniProt A2AXI2 names the enzyme "23S rRNA (adenine(2503)-C(8))-methyltransferase" and says it specifically methylates position 8 of adenine 2503 in 23S rRNA [file:genes/STAWA/cfr/cfr-uniprot.txt]. The RNA paper identifies 8-methyladenosine as the Cfr product and states that resistance is provided by methylation at the 8 position [PMID:19144912].

The fetched GOA has several broad or wrong electronic terms. `GO:0016433` and `GO:0070475` are good current parents; tRNA modification/methylation should be removed for Cfr. The AMR mapping records `ARO:3000202` as `sssom:NoTermFound` because `GO:0070040` is the C2/RlmN activity and no C8-specific Cfr term exists [file:projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml]. The review proposes `23S rRNA A2503 C8 methyltransferase activity`.

## Deep research (2026-12-27): attempted and failed

`just deep-research-claude-code STAWA cfr` was run **three times** and failed each time — the
claude-code provider exited non-zero and the recipe reported "All providers failed", twice at a 600 s
timeout and once at 1700 s. No `cfr-deep-research-claude-code.md` was produced, and **nothing was
written under a provider name**: CLAUDE.md forbids authoring a file named `-deep-research-<provider>.md`
oneself, and that rule is followed here.

So this review has no provider deep research, and the gap is recorded rather than hidden. It is the
largest review in this batch (14 adjudicated rows) and was already substantively complete before the
attempt, resting on the HAMAP-curated record and the primary literature; nothing in it depended on the
research that failed to generate. Retrying it is a reasonable follow-up, but three failures is enough to
stop rather than keep burning the window.
