# PLABA SERA3 notes

## Scope

SERA3 (`A0A509AC44`, `SERA3_PLABA`, `PBANKA_0304900`) is the next absent
*P. berghei* candidate after the reviewed PIMMS43/PB47 queue in the
`projects/EUKARYOTIC_PATHOGENS/candidate_genes.tsv` order.

## Literature read

- PMID:18419771 has full text in `publications/PMID_18419771.md`. It raises an
  anti-PbSERA3-N serum, makes a transgenic line expressing TAP-tagged PbSERA3
  from the endogenous promoter, detects 130, 72 and 55 kDa PbSERA3 forms in
  blood stages and a 55 kDa main liver-stage form, places blood-stage PbSERA3 in
  the parasitophorous vacuole before processing, and shows host-cytoplasm
  leakage late in liver-stage development.
- PMID:30941868 has full text in `publications/PMID_30941868.md`. It is
  primarily a PbSUB1 paper. It directly shows that SERA3 is expressed in blood
  schizonts and gametocytes and that two terminal PbSERA3 processing events in
  activated-gametocyte supernatants are PbSUB1-dependent. The male-gamete
  egress phenotype belongs to PbSUB1 perturbation and should not be transferred
  to PbSERA3.
- PMID:24089525 was fetched as `publications/PMID_24089525.md` because UniProt
  cites it for proteolytic cleavage, but the cache is abstract-only and the
  cached abstract does not name SERA3. This review therefore does not cite that
  paper.

## GOA row decisions

- `GO:0020003` symbiont-containing vacuole: accepted. Direct P. berghei
  evidence places PbSERA3 in the PV/PV-compatible compartments.
- `GO:0030430` host cell cytoplasm: kept as non-core. The location is directly
  observed in late liver stages after PVM rupture, but the core pool appears to
  be in the parasite/PV before rupture.
- `GO:0005576` extracellular region: accepted as a broad consequence of signal
  peptide-driven secretion beyond the parasite plasma membrane.
- `GO:0005886` plasma membrane: marked over-annotated and a UniProt check was
  recorded. The SubCell row rests on `Cell membrane` transferred from Q9TY95,
  the *P. falciparum* PfSERA5 paralog, while Pace et al. name PfSERA6 as the
  *P. falciparum* ortholog when comparing PbSERA3 processing and the direct
  P. berghei localization papers do not demonstrate a plasma-membrane pool for
  PbSERA3.
- `GO:0008234` cysteine-type peptidase activity and `GO:0006508` proteolysis:
  accepted as sequence-supported C1/cysteine-type SERA annotations, with the
  important caveat that PbSERA3 has not itself been purified for a peptidase
  assay and its substrates are unknown.

## PAINT follow-up

UniProt places A0A509AC44 in PANTHER family `PTHR12411`, but `just paint-losses
PLABA SERA3` reported:

```text
# PAINT losses on the SERA3 (A0A509AC44) lineage

- PTHR12411: A0A509AC44 is not a leaf of this tree; losses not checked.
No IRD or IKR loss on this gene's lineage.
```

P. berghei also remains one of the PlasmoDB taxa with no exported IBA rows, so
even a correctly placed PANTHER leaf would not currently produce a QuickGO IBA
row.
