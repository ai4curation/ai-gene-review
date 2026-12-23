# CyRPA notes

## Scope

I reviewed CyRPA (Q8IFM8; PF3D7_0423800) as the PlasmoDB candidate after RH5. `just fetch-gene PLAF7 CyRPA`
seeded 31 current GOA rows and one new cached paper, `PMID_22593616.md`; `just fetch-gene-pmids PLAF7 CyRPA`
confirmed that the remaining six cited PMIDs were already cached. Automated deep research was not available
in this environment: Falcon and Perplexity were unavailable and the `deep-research-falcon` recipe only had
`claude_code` as a remaining provider.

`just paint-losses PLAF7 CyRPA` reported:

```text
No PANTHER family in CyRPA-uniprot.txt; losses not checked.
```

CyRPA therefore has the same Plasmodium IBA-export problem noted in the eukaryotic-pathogen PAINT diagnosis,
but in this case there is not even a PANTHER family on the UniProt record from which PAINT could propagate.

## Core curation calls

- The two negated `GO:0004308 exo-alpha-sialidase activity` rows are accepted. CyRPA has a six-bladed
  beta-propeller fold with distant similarity to sialidases, but both structure papers found that the
  catalytic features are missing and the recombinant protein lacks measurable sialidase activity.
- Three co-immunoprecipitation or colocalisation-only `GO:0005515 protein binding` rows are removed as
  uninformative. The five direct RH5/Ripr contact rows are modified to `GO:0140378 protein complex scaffold
  activity`, because those papers show that CyRPA bridges RH5 and Ripr to assemble the RH5-CyRPA-Ripr
  invasion complex.
- The root `GO:0032991 protein-containing complex` row is modified to an NTR for `RH5-CyRPA-Ripr invasion
  complex`, reusing the term already proposed by the PLAF7 RH5 review.
- All `GO:0044409 symbiont entry into host` rows are modified to `GO:0085017 entry into host cell by a
  symbiont-containing vacuole`, as in the existing PLAF7 RH5 review. The CyRPA experiments assay merozoite
  invasion of erythrocytes, not entry into the host organism or a tissue.
- The 2015 Reddy et al. paper supported the RH5/PfRipr/CyRPA complex and the microneme-to-surface route,
  but its GPI-anchor model for CyRPA was superseded. I retained the surface-localisation rows while avoiding
  that membrane-anchor claim.

## Evidence by paper

- `PMID:22593616` is abstract-only in the cache. It supports the initial apical localisation and antibody
  inhibition of parasite growth, but I used only abstract text.
- `PMID:27374406` is abstract-only in the cache. Its abstract supports conditional CyRPA loss causing a
  failure of merozoite invasion and colocalisation of CyRPA, RH5 and PfRipr at the junction.
- `PMID:30542156` is abstract-only in the cache. Its abstract supports the Rh5-CyRPA-Ripr cryo-EM structure
  and CyRPA's role as a critical mediator of complex assembly.
- `PMID:25583518`, `PMID:28186186`, `PMID:28195038` and `PMID:28195530` are full-text caches and were used
  for detailed complex, direct-interaction and sialidase evidence.
