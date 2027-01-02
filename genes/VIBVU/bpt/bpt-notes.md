# bpt (Vibrio vulnificus CMCP6, Q8DAR7) review notes

## Sources and literature search

No provider deep research was run for this gene. I reviewed Bpt from the fetched UniProt record (BPT_VIBVU), the GOA file (five IEA rows), and the literature. A PubMed search for the protein's primary characterisation found one paper, Graciet et al. 2006 (PMID:16492767, PNAS 103:3078-83). UniProt cites it as the experimental source for both catalytic activities and for the function statement. Only the abstract is cached, but the abstract states the key result directly. I found no other primary study of V. vulnificus Bpt, and no in vivo substrate or degradation study.

## Biology

- Bpt is an ATE1 (R-transferase) relative with a hybrid specificity. It takes Leu from Leu-tRNA and adds it to N-terminal Asp or Glu [source: PMID:16492767 "Although it is a sequelog of eukaryotic R(D,E,C*)-transferases, this prokaryotic transferase exhibits a hybrid specificity, conjugating Nd(p) Leu to Nd(s) Asp or Glu."].
- This is the N-degron-creating step of the bacterial N-end rule pathway [source: PMID:16492767 "The recognition of secondary destabilizing N-terminal residues (Nd(s)) is preceded by conjugation of an Nd(p) residue to Nd(s) of a polypeptide substrate."].
- In bacteria the degradation step uses ClpAP, not ubiquitin [source: PMID:16492767 "In prokaryotes, substrates bearing the Nd(p) residues Leu, Phe, Trp, or Tyr are degraded by the proteasome-like ClpAP protease."].
- E. coli Aat, by contrast, modifies N-terminal Arg or Lys. That is the EC 2.3.2.6 reaction behind GO:0008914 [source: PMID:16492767 "In prokaryotes such as Escherichia coli, Nd(p) residues Leu (L) or Phe (F) are conjugated, by the aat-encoded Leu/Phe-transferase (L/F(K,R)-transferase), to N-terminal Arg or Lys"].

## Annotation decisions

- **GO:0004057 (arginyl-tRNA--protein transferase activity), REMOVE.** The donor is wrong. This is over-propagation of the ATE1-domain InterPro2GO mappings (IPR007471, IPR007472) into the Bpt subfamily. Those mappings are correct for eukaryotic ATE1, so the remedy is a curated-rule exclusion or a fix at the PANTHER node, not deletion of the mapping. I recorded no source defect because I have not verified which node or resource should change.
- **GO:0071596 (ubiquitin-dependent N-end rule pathway), REMOVE.** This comes from the InterPro2GO mapping of IPR017138, which is the bacterial Bpt family itself, so the term is wrong for every member. I recorded a CONFIRMED INTERPRO source defect asking for the mapping to be deleted. The mapping appears in `rules/arba/_interpro2go.txt`: IPR017138 maps to GO:0008914 and GO:0071596.
- **GO:0008914, MODIFY.** The replacements are GO:0016755 (an existing term usable now) and the proposed new term.

## Gap check for the proposed term

Proposed term: "aspartate/glutamate leucyltransferase activity", for RHEA:50412 and RHEA:50420 (EC 2.3.2.29).

Searched on 2026-12-08:
- **File:** the go-ontology working copy at `/home/user/go-ontology/src/ontology/go-edit.obo`.
  - That checkout is on a feature branch (`claude/zen-meitner-rsk71c`), not master.
  - File modification time: 2026-12-07 08:07 UTC.
  - Git commands against that checkout were refused in this isolated worktree, so I could not read `origin/master` directly.
- **Queries and hits:**
  - `RHEA:50412`, `RHEA:50420`, `EC:2.3.2.29`, `aspartate/glutamate leucyl`: no hits.
  - `leucyltransferase`: only the GO:0008914 synonym from EC:2.3.2.6.
- **OLS cross-check:** the GO query "leucyltransferase" returned only GO:0008914.
- **Nearest terms:**
  - GO:0008914 is defined for N-terminal Arg/Lys acceptors; its RHEA xrefs are RHEA:12340 and RHEA:50416, both narrowMatch.
  - GO:0004057 uses Arg-tRNA as the donor.
- **Parent:** GO:0016755 aminoacyltransferase activity. This is also the broadMatch target staged in `projects/RHEA/rhea2go.sssom.yaml`.
