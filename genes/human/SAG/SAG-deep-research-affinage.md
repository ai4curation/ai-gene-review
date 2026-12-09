---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SAG
affinage_run_date: 2026-06-10T07:46:29
uniprot_accession: P10523
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SAG (human)

## Current model (mechanistic narrative)

SAG (visual arrestin / arrestin-1) terminates rod phototransduction by binding light-activated, rhodopsin-kinase-phosphorylated rhodopsin and sterically occluding transducin, the second step of a two-step receptor deactivation mechanism [PMID:3040978]. Arrestin and transducin share overlapping contact sites on metarhodopsin II, accounting for this competitive, desensitizing mode of inhibition [PMID:10969086]. In its basal state arrestin is held inactive by a hydrogen-bonded polar core (Arg175, Asp30, Asp296, Asp303, Arg382); engagement of the phosphorylated receptor C-terminus disrupts this core to trigger a global conformational rearrangement that licenses high-affinity binding, and polar-core mutations bypass the phosphorylation requirement entirely [PMID:10206946]. The receptor-bound conformational change centers on the finger loop (residues 67–79), which moves toward the receptor and acts as the activation sensor specifically detecting the active rhodopsin conformation, while the relative N- and C-domain orientation is preserved rather than opening clam-shell-like [PMID:23091036, PMID:33159335]; the C-edge loops engage the membrane as an anchor in a phosphate-activation-dependent manner [PMID:28220785]. Arrestin binding is coupled to chromophore turnover: its release is thermodynamically linked to all-trans-retinal reduction and chromophore exchange, and persistent all-trans-retinal traps arrestin on photoproducts to block recycling [PMID:1386362, PMID:15591052]. Inositol phosphates bind the N-domain basic patch and displace the arrestin C-tail to prime, but not fully activate, the receptor-binding state [PMID:34678158].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0060089 molecular transducer activity, GO:0008289 lipid binding
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-9709957 Sensory Perception, R-HSA-162582 Signal Transduction
- **partners:** RHO
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1987 | High | Photoactivated rhodopsin is deactivated by a two-step mechanism: rhodopsin kinase phosphorylates light-activated rhodopsin at multiple sites (partially suppressing transducin activation), and then the 48 kDa S-antigen/arrestin binds specifically to phosphorylated rhodopsin to potentiate inhibition, most likely by competing with transducin for binding to phosphorylated rhodopsin. | PMID:3040978 | Journal of receptor research |
| 1992 | High | Arrestin (SAG) must dissociate from phosphorylated metarhodopsin II to allow rhodopsin recycling; reduction of the photolyzed chromophore all-trans-retinal to all-trans-retinol is essential for arrestin release, chromophore replacement, and phosphate hydrolysis. If all-trans-retinal persists, it forms pseudo-photoproducts (M380) that bind arrestin tightly and block the phototransduction cascade. | PMID:1386362 | The Journal of biological chemistry |
| 1999 | High | Visual arrestin maintains an inactive conformation through a hydrogen-bonded 'polar core' network involving residues Arg175, Asp30, Asp296, Asp303, and Arg382. Interaction of the phosphorylated receptor C-terminal segment with arrestin disrupts this polar core, triggering a global conformational rearrangement that enables high-affinity binding to activated rhodopsin. Mutations disrupting polar core residues bypass the requirement for receptor phosphorylation, allowing arrestin to bind activated unphosphorylated rhodopsin. | PMID:10206946 | The Journal of biological chemistry |
| 2000 | Medium | Arrestin contacts rhodopsin via at least three regions: residues 11–30 and 51–70 (N-domain) and residues 231–260 (C-domain), as identified by peptide competition assays. These arrestin peptides also compete with transducin (Gt) binding to metarhodopsin II, indicating that arrestin and transducin share overlapping binding sites on rhodopsin, consistent with the steric competition model of desensitization. | PMID:10969086 | The Journal of biological chemistry |
| 2004 | High | Arrestin release from rhodopsin and all-trans-retinal release from the opsin are thermodynamically linked events with similar activation energies; arrestin binding slows retinal release approximately 2-fold and abolishes its pH dependence. Fluorescence labeling of arrestin mutants I72C and S251C revealed burial of these sites at the rhodopsin-arrestin or phospholipid-arrestin interface upon binding to phosphorylated light-activated rhodopsin. Arrestin also binds a post-Meta II photodecay product (possibly Meta III), suggesting a role in limiting free retinal accumulation. | PMID:15591052 | The Journal of biological chemistry |
| 2012 | High | Upon binding to phosphorylated light-activated rhodopsin, the 'finger loop' (residues 67–79) of arrestin-1 moves toward the receptor but does not fully extend. A loop containing residue 139 moves unexpectedly away from the finger loop, facilitating receptor binding. Distal loops at residues 157 and 344 show smaller movements. The relative N- and C-domain orientation remains largely unchanged, contradicting a 'clam-shell' opening model of arrestin activation. | PMID:23091036 | Proceedings of the National Academy of Sciences of the United States of America |
| 2017 | High | The C-edge loops of arrestin-1 function as a membrane anchor during rhodopsin binding. Activation of arrestin by receptor-attached phosphates is required for C-edge engagement with the membrane. The C-edge adopts distinct conformations and orientations in the pre-complex (phosphate-activated but not yet tightly bound) versus the high-affinity receptor-bound complex. | PMID:28220785 | Nature communications |
| 2020 | High | Comprehensive mutagenesis of the finger loop in bovine visual arrestin-1 established that the finger loop is the key element of the activation sensor. The majority of finger loop residues are important for binding to light-activated phosphorylated rhodopsin, and six mutations specifically affect binding to the activated (but not phosphorylated-inactive) rhodopsin form, demonstrating that the finger loop specifically detects the active receptor conformation. | PMID:33159335 | Journal of neurochemistry |
| 2021 | High | Inositol phosphates (InsPs) bind to the N-domain basic patch of visual arrestin (Arr1), displacing its C-tail and priming arrestin for interaction with rhodopsin. Crystal structures of bovine Arr1 in ligand-free state (with near-complete C-tail model) and InsP-bound states show that C-tail displacement by InsPs is insufficient to activate arrestin (polar core remains intact), suggesting InsPs prime but do not fully activate Arr1. | PMID:34678158 | Structure (London, England : 1993) |

## Citations

- PMID:10206946
- PMID:10969086
- PMID:1386362
- PMID:15591052
- PMID:23091036
- PMID:28220785
- PMID:3040978
- PMID:33159335
- PMID:34678158
