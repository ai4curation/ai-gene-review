# Fel d 4 (cat lipocalin, UniProt Q5VFH6) — curation notes

Curated from the ALLERGENS backlog (worklist: `uv run ai-gene-review fetch-gene FELCA Q5VFH6 -u Q5VFH6`).
Dir/file alias `Feld4` (UniProt entry ALL4_FELCA has no gene symbol).

- Secreted **lipocalin** (calycin superfamily); minor cat allergen, binds IgE.
- Function: odorant/pheromone carrier; acts as a **kairomone** detected by the prey
  vomeronasal organ, inducing fear in mice
  [source: file:FELCA/Feld4/Feld4-uniprot.txt "May be a pheromone carrier. Acts as a kairomone, detected by"]
  (UniProt FUNCTION cites PMID:20478258).
- Curation: ACCEPT odorant binding (IBA/IEA) + extracellular region (IBA/IEA);
  MARK_AS_OVER_ANNOTATED generic small molecule binding (GO:0036094); add NEW
  pheromone binding (GO:0005550) as a specific refinement.
- Core function: pheromone/odorant binding (lipocalin carrier) in extracellular region.
- Contrast with Fel d 1: evolved function is **characterized** (lipocalin carrier),
  so low function-uncertainty despite allergenicity.

## 2026-12-22 — re-review (second look, no prior history record)

**The substantive correction of this batch.** The first pass proposed a NEW `GO:0005550`
pheromone binding row, citing UniProt's "May be a pheromone carrier. Acts as a kairomone..."
line. Reading the paper behind that line (PMID:20478258, Papes et al. 2010, PMC2873972) in
full shows the opposite inference:

- Recombinant Fel d 4 was expressed **in E. coli as an MBP fusion** — so it carries no
  cat-derived cargo — and
  [source: PMID:20478258 "this ligand is sufficient to promote significant defensive behaviors and ACTH release in wild-type mice"],
  with TRPC2-dependent vomeronasal calcium transients and AOB cFos, and
  [source: PMID:20478258 "Our analysis indicates that detection of cat Feld4 through the VNO sensory system induces defensive behavior."].
- The experiments therefore show that **the protein is the signal**, not that it binds one.
  The hedged first clause of UniProt's FUNCTION line has no evidence of its own; the single
  `ECO:0000269|PubMed:20478258` tag covers the whole line.
- Withdrew the NEW row; core MF is now `GO:0005549` odorant binding.

Also:
- Added the measured ligand profile (PMID:35991307; Q5VFH6 in their methods: IBMP,
  2-isopropylphenol, octanamine, 3,7-dimethyl-1-octanol; cavity ~37 A^3; Ki values flagged
  imprecise) and PMID:41286560, the 2026 Fel d 4 crystal structure and C-terminal
  cross-reactive epitope paper.
- `GO:0036094` relabelled to KEEP_AS_NON_CORE.
- Raised as a suggested question whether GO should carry an interspecific-semiochemical
  (kairomone) activity term, **and** the prior question of whether detection by a
  heterospecific receiver is a function of the emitter's gene at all: the same reasoning
  would make allergenicity a function, which this project treats as a property of the human
  immune response. Deliberately did not propose the term.
