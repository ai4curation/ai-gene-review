# holA (MG315, Q49416) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012, PMID:22817898) mismatch
work, batch 2: genes the model calls essential or near-lethal although Glass et al. 2006
(PMID:16407165) reported transposon disruption mutants (Figure 6A class "predicted
essential, disrupted").

## Literature search (manual; no deep-research provider available)

Date: 2026-12-06. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `Mycoplasma clamp loader` | 0 | none |
| `Mycoplasma DNA polymerase III holoenzyme` | 2 | none on the clamp loader: PMID:9352922 (E. coli DnaE active site, mentions Mycoplasma DnaE sequences), PMID:9685491 (PHP domains) |
| `Mycoplasma genitalium DNA replication proteins` | 15 | none on HolA; PMID:17680349 (DnaA N-domain NMR), PMID:30252643 (oriC plasmid), PMID:22817898 (whole-cell model) |
| `holA delta subunit essential Bacillus subtilis replicase` | 0 | none |
| `Bacillus subtilis DNA polymerase III reconstitution delta tau` | 1 | PMID:23268446 (SPP1 rolling-circle system; adds the B. subtilis tau-delta-delta' loader as one complex, so it does not test delta alone; not cited) |
| `Bruck I[Author] O'Donnell M[Author] gram-positive` | 4 | PMID:10878011 (S. pyogenes replicase: PolC, tau, delta, delta', beta) |
| `delta subunit clamp loader wrench beta opening` | 3 | PMID:11525728 (E. coli delta-beta structure, delta is the wrench), PMID:12851392, PMID:12582167 |
| `Mycoplasma pneumoniae essential genes transposon` | 5 | none directly; essentiality paper found by next query |
| `Lluch-Senar M[Author] minimal cell essentiality small ORFs` | 1 | PMID:25609650 (M. pneumoniae essentiality, full text + supplementary tables) |
| `JCVI-syn3A essential genes minimal cell` | 8 | PMID:30657448 (Breuer 2019 syn3A metabolism; metabolic genes only, no replisome data) |
| `Hutchison CA[Author] design synthesis minimal bacterial genome` | 3 | PMID:27013737 (syn3.0, abstract only in cache) |

No paper assays M. genitalium HolA (MG315), or any Mycoplasma clamp loader, by
biochemistry, structure, localisation or reconstitution. No Mycoplasma replisome
reconstitution was found. The function rests on family membership.

## Is MG315 really the delta subunit?

See `holA-bioinformatics/RESULTS.md` (script `align_delta.py`).

- 297 aa, PE 3. Full-length matches to NCBIfam TIGR01128 (holA, 2-281), InterPro
  IPR005790 / PANTHER PTHR34388 (delta subunit family), and the C-terminal clamp-loader
  oligomerization domain IPR008921 (180-292), the domain by which delta packs into the
  pentameric loader.
- Pairwise: 47% identity to M. pneumoniae MPN450; 23% over 267 aa to B. subtilis HolA
  (z 5.7 vs shuffles); only a short central segment aligns to E. coli HolA (z 2.5). The two
  characterized deltas of B. subtilis and E. coli are themselves only 18% identical
  (z 6.0), so the low identity is typical of the family. The PANTHER tree places MG315
  in PTHR34388:SF1 under the family root with no duplication on the path, and calls
  E. coli HolA a one-to-one ortholog (15% identity over 290 columns).
- The genome has a complete loader gene set: dnaX MG419 (tau only; M. genitalium, like
  other Firmicutes/Mollicutes, has no gamma or chi/psi), MG007 (unnamed in UniProt but a
  full-length NCBIfam NF004488 delta-prime match), MG315 (delta), dnaN MG001 (beta).
  MG315 is the only delta-family protein in the proteome (UniProt search on IPR005790 /
  TIGR01128 / PTHR34388, 2026-12-06).
- The same three-subunit loader (tau, delta, delta') is the experimentally defined
  loader of Gram-positive replicases [PMID:10878011 "The tau also binds the delta and
  delta' subunits to form a taudeltadelta' \"clamp loader.\""], and delta is the subunit
  that opens beta [PMID:11525728 "The delta subunit of the gamma complex binds to the
  beta ring and opens it."].
- Conclusion: the assignment is sound on family evidence. "Probable" in the UniProt
  name is fair, because nothing has been measured, not because a better candidate
  exists. I make no residue claim: the E. coli hydrophobic-plug residues (Leu73/Phe74)
  fall outside the pairwise-alignable region.

## Can the clamp loader work without delta?

- In the characterized systems delta is the subunit that opens the clamp; tau and
  delta' power and position it (PMID:11525728, PMID:12851392 abstract: delta' "acts as a
  backboard"). I found no report of a bacterial tau/delta' complex loading beta without
  delta, and no Mycoplasma data at all.
- The genome has no second delta-family protein. MG007 is a delta' (AAA+ fold), not a
  delta, and shows no similarity to MG315 above background.
- Without clamp loading, PolC (MG031) and DnaE (MG261) would lack the beta clamp they use
  for processive synthesis. That the model's holA strain grows but cannot finish
  replication is a reasonable consequence of its encoded biology.

## Whole-cell model (Karr 2012) — what it says about holA

- Model output (CovertLab/WholeCell commit 6cdee6b355aa0f5ff2953b1ab356eea049108e07,
  data/deletionStrainSimulations.json and data/allDeletionSimulations.json; numbers as
  given in the batch brief, not re-read here): holA has no metabolic reaction; it is a
  subunit of the replisome / DNA polymerase holoenzyme in the replication submodel. 6/6
  simulated holA disruption strains keep growing (about 0.15-0.21 h-1; wild type about
  0.16) but never divide because replication does not finish.
- The model's functional assignment (holA = Pol III delta, a replisome subunit required
  for replication) agrees with the reviewed annotation. The model does not represent the
  clamp-loading step separately from the holoenzyme, so it cannot distinguish a slow
  (unclamped) replication from none.
- The paper itself never discusses holA; it only counts it in Figure 6A.

## Essentiality mismatch: why can the real cell lose holA?

Candidate explanations (brief items a-e):

- **(a) The insertion did not inactivate the gene / mixed population.** Plausible but
  unverified. I could not read the Glass 2006 supplementary insertion table (PMC
  supplementary files are behind a challenge page; Europe PMC does not serve them because
  the article is not in the open-access subset), and the Hutchison 1999 screen
  (PMID:10591644) is not cached. Whether the MG315 insertion is near the 3' end (which
  could leave the N-terminal beta-binding domain but should still remove the C-terminal
  oligomerization domain, 180-292) is therefore unknown. Glass 2006 isolated clonal
  mutants but a strain carrying a duplicated or partially functional copy cannot be
  excluded from the abstract.
- **(b) Another gene product does the job.** Not supported: no delta paralog in the
  proteome; the loader subunits that remain (tau, delta') have distinct, non-overlapping
  roles in characterized loaders. Medium supply is irrelevant for a replisome subunit.
- **(c) Model's gene-function assignment wrong.** Not supported: family HMMs,
  PANTHER placement and the complete tau/delta'/delta/beta gene set all support MG315 as
  delta. The model is, if anything, coarse (holoenzyme as an all-or-nothing complex)
  rather than wrong about the gene.
- **(d) Function real but not essential.** Possible only in a weak form: some
  replication could continue with clamp-free polymerase or a delta-less loader with very
  low activity, producing a very sick strain. No evidence either way in Mycoplasma.
- **(e) Later screens disagree with Glass 2006.** Supported for the closest relative.
  In M. pneumoniae (Lluch-Senar 2015, PMID:25609650, Supplementary Tables S1 and S2,
  read 2026-12-06 from the Europe PMC supplementary archive) holA MPN450 is one of the 37
  genes in the hand-picked essential gold set; it has 15 insertions at the relaxed
  threshold (7 reads per insertion, class F, fitness) and 0 at the stringent threshold
  (41 reads, class E, essential). holB MPN007 behaves the same (8 insertions relaxed, F;
  2 stringent, E), as does dnaN MPN001 (0 insertions, E). The authors note that genes
  with this pattern can yield isolatable but severely impaired clones [PMID:25609650
  "The 3 isolated E clones come out as fitness with the relaxed seven reads per insertion
  threshold, suggesting that they are severely affected in their growth."]. JCVI-syn3A,
  whose genome was reduced by deleting genes found non-essential in M. mycoides, still
  carries holA (JCVISYN3A_0826, NCBI protein AVX54988, CDD HolA region 2-291) and the
  delta' gene (JCVISYN3A_0044, AVX54594, pfam13177), read from NCBI Protein
  2026-12-06; this is a genome-content observation, not a measured essentiality.

### Measured growth of the holA disruption strain (added on coordinator's note)

The authors' repository CovertLab/WholeCell (commit
6cdee6b355aa0f5ff2953b1ab356eea049108e07), data/singleGeneDeletions.xls, gives the Karr
lab's measured doubling times of disruption strains (read from a local CSV conversion,
2026-12-06): holA (MG_315, "DNA polymerase III, delta subunit, putative", plate 40.2)
8.34, 9.19 and 8.77 h, mean 8.77 h, SD 0.43, normalized 0.97; wild type (Venter strain)
9.03 h, SD 0.89, 9 replicates. For comparison thyA (MG_227) is 13.6 h, normalized 1.51.
So the holA strain grows at the wild-type rate. The paper says the lab "experimentally
measured the growth rates of twelve single-gene disruption strains", two of them
predicted nonviable (Figure 7A); the table holds more strains than that. The table gives
no insertion position.

This sharpens the mismatch. A strain lacking the only delta subunit growing like wild
type is hard to reconcile with (i) the essential/severe-fitness behaviour of the
M. pneumoniae ortholog and (ii) the role of delta in every characterised clamp loader.
A sick-but-viable null (the weak form of (d), or (e)) predicts a slow strain, which is
not what was measured. What fits wild-type growth is either (a) the insertion leaves a
functional HolA (a 3'-terminal insertion leaving the folded domains, a merodiploid or
duplicated copy, or a mixed culture with wild-type cells), or a strong form of (d)/(c)
in which M. genitalium simply does not need delta (or MG315 is not the working delta),
for which there is no positive evidence.

Verdict: cannot be decided definitively. The evidence favours (a) — the
M. genitalium disruptant most likely retains functional HolA — over (b), (c) or (d);
(e) supports essentiality of the ortholog but a severely impaired null is contradicted
by the measured wild-type doubling time. The model's prediction (growth without
division) follows from its encoded, and probably correct, biology; the mismatch more
likely lies in what the disruption strain is. Mapping the insertion would settle it.

## Annotation decisions (summary)

- GO:0003887 DNA-directed DNA polymerase activity (IEA, EC 2.7.7.7): REMOVE. Delta has
  no polymerase active site; UniProt puts EC 2.7.7.7 on every Pol III holoenzyme subunit.
- NEW GO:0003689 DNA clamp loader activity, contributes_to (ISS from E. coli/B. subtilis
  delta): the subunit's real activity.
- GO:0003677 DNA binding (IEA InterPro): MARK_AS_OVER_ANNOTATED. Neither matching
  InterPro entry describes a DNA-binding domain; delta's role is beta binding and opening.
  DNA engagement belongs to the assembled loader and is entailed by clamp loader activity.
- GO:0006260 DNA replication (IEA) and GO:0006261 DNA-templated DNA replication (IBA):
  ACCEPT; opening the clamp is a step of replication that delta performs.
- GO:0009360 DNA polymerase III complex (IBA): ACCEPT. GO:0043846 (DNA polymerase III,
  clamp loader complex) would be more specific, but in GO (go-plus 2026-07-26) it is a
  subclass of GO:0140513 nuclear protein-containing complex with in_taxon Eukaryota, and
  its definition is the E. coli heptamer with gamma and chi/psi, which Mycoplasma lacks.
  Raised as a suggested question rather than used.
- GO:0071897 DNA biosynthetic process (IEA, inferred from GO:0003887): MARK_AS_OVER_ANNOTATED;
  it rests on the polymerase activity being removed.
