# CBP2 notes

CBP2/GEXP07 (Q8IEJ0, PF3D7_1301700) is a reviewed 245 aa
P. falciparum 3D7 PEXEL protein with no PANTHER family. `just paint-losses
PLAF7 CBP2` reported "No PANTHER family in CBP2-uniprot.txt; losses not
checked."

Deep-research status:

- `just deep-research-falcon PLAF7 CBP2 --fallback perplexity-lite` failed:
  Falcon was unavailable and the configured fallback provider was also
  unavailable. No provider `CBP2-deep-research-*.md` file was produced.
- `just mod-description-deep-research PLAF7 CBP2` skipped PLAF7 because no MOD
  description provider is configured for this organism.

## Evidence summary

- Zuegge et al. 2001 is abstract-only in the local cache and describes the PATS
  apicoplast-targeting predictor. It does not name CBP2 and predates the
  current direct localization of GEXP07 at Maurer's clefts.
- Hermand et al. 2016 has full text in the local cache. The paper identified
  CBP1 and CBP2 as predicted PEXEL proteins with short extracellular loops,
  reported staining of intact infected erythrocytes by anti-CBP antibodies, and
  showed that CBP2-loop peptide binds CX3CL1 and inhibits infected-erythrocyte
  adhesion to immobilized CX3CL1.
- Sleebs et al. 2014 has full text in the local cache. It epitope-tagged the
  then-uncharacterized Hyp8/GEXP07 protein and independently placed it at
  SBP1-containing Maurer's clefts before the later CBP2 surface-localization
  report.
- Saxena et al. 2019 is abstract-only in the local cache. Its abstract reports
  in-vitro ATP, nucleic-acid, and PfSBP1 binding by the recombinant
  cytoplasmic domain of CBP2.
- McHugh et al. 2020 has full text in the local cache and is the core paper for
  GEXP07. GEXP07-GFP localizes to the central Maurer's cleft, co-precipitates
  with MAHRP1/GEXP10/PfEMP1, and is needed for normal Maurer's-cleft
  morphology, knob architecture, PfEMP1 surface expression, and CSA adhesion.
  The same paper could not detect GEXP07-GFP at the infected erythrocyte
  membrane by shearing or trypsin cleavage, arguing against a major asexual
  RBC-surface GEXP07 population.

## Curation decisions

- Keep `GO:0020036` Maurer's cleft as the best resident location.
- Remove the old GeneDB `GO:0020011` apicoplast row. CBP2 is a PEXEL exported
  protein, and direct GEXP07-GFP data now place it at Maurer's clefts.
- Mark both `GO:0020002` host cell plasma membrane rows as over-annotated:
  the 2016 surface-antibody data suggest some cell-surface exposure, but the
  2020 full-length GEXP07-GFP paper did not detect a red-cell-membrane pool.
- Modify the CX3CL1 `GO:0005515` row to `GO:0019960` C-X3-C chemokine binding and
  remove the SBP1 and MAHRP1 bare protein-binding rows under the generic
  protein-binding policy.
- Keep ATP binding as a non-core in-vitro activity of the recombinant
  cytoplasmic domain until it is connected to the MAHRP1/GEXP10 PfEMP1-loading
  hub in parasites. Mark nucleic-acid binding as over-annotated because the
  activity is also in vitro and its cytoplasmic-domain location in an enucleate
  host erythrocyte makes it less plausible as a genuine secondary activity.
- Modify the two generic process rows to proposed terms for PfEMP1 delivery to
  the host cell plasma membrane and Maurer's-cleft organization.

## PANTHER/PAINT follow-up

CBP2/GEXP07 and CBP1/GEXP10 have no PANTHER family despite forming a
Plasmodium-restricted Hyp8 pair with experimental Maurer's-cleft and adhesion
evidence. A candidate upstream request should classify the two P. falciparum
paralogs and avoid seeding host-cell-plasma-membrane localization until the
2016 CBP surface data and 2020 GEXP07-GFP Maurer's-cleft data are reconciled.
