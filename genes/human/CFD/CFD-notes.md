# CFD (human, UniProt P00746) — review notes

Curation journal for `CFD-ai-review.yaml`. Status DRAFT. Reviewed 2026-12-22. All 39 GOA rows reviewed;
rows sharing a term share a verdict.

## What the gene is

Complement factor D (adipsin): a 228-residue mature trypsin-like serine protease (peptidase S1, catalytic
triad His66/Asp114/Ser208 in precursor numbering) secreted mainly by adipocytes. It circulates in an active
but self-inhibited conformation and has one natural substrate, factor B in the C3bB (or C3(H2O)B)
pro-convertase. Factor D binds the open form of C3bB through an exosite 25 Å from its catalytic centre;
the substrate displaces the self-inhibitory loop and factor D cleaves the Arg234-Lys235 bond of factor B,
giving C3bBb [source: PMID:21205667 "Factor D specifically binds the open conformation of factor B through a site distant from the catalytic center and is activated by the substrate, which displaces factor D's self-inhibitory loop."]. The pro-form is activated by removal of a five-residue activation peptide by the
MASP-3 isoform of MASP1 [source: file:human/CFD/CFD-uniprot.txt "CFD is activated by the removal of 5 residues at the N-terminus, named activation peptide, by the MASP-3 isoform of MASP1."].

## Sources read

- `CFD-uniprot.txt`: FUNCTION, CATALYTIC ACTIVITY, ACTIVITY REGULATION, SUBCELLULAR LOCATION, DOMAIN, PTM,
  DISEASE, active-site and self-inhibitor loop features. DE/keyword/DR GO lines not cited as support.
- `publications/PMID_*.md` for all nine PMIDs cited by GOA rows (all already in the working tree).
  Full text cached for 21205667 and 23533145; 1374388, 19056867, 22362762, 874324 and 9748277 are
  abstract-only; 497171 and 6769474 are title-only (no abstract in PubMed), so their rows (curator-read)
  are deferred to, quoting the title and the curated UniProt statements that cite them.
- Reactome entries cached at HEAD for R-HSA-173745, R-HSA-183122, R-HSA-481007, R-HSA-6798748 and
  R-HSA-6800434 (materialized into `reactome/` from HEAD for quote validation); their titles were filled
  from the cached `display_name`. R-HSA-173736 is not cached and reactome.org is blocked, so its title
  stays a placeholder.
- QuickGO REST: `ontology/go/terms/{ids}/ancestors?relations=is_a,part_of` for GO:0031638, GO:0051604,
  GO:0004252, GO:0008236, GO:0006957, GO:0031093, GO:0034774, GO:1904813. Confirmed zymogen activation is
  is_a protein maturation and is_a proteolysis (basis for the TOO_GENERAL calls), and GO:0004252 is_a
  GO:0008236.
- Validation showed GO:0005615 extracellular space is obsolete in the current GO snapshot, so the core
  function location is GO:0005576 extracellular region.

## PubMed searches (eutils via MCP)

- `complement factor D deficiency Neisseria` → 3 hits; read abstract of PMID:16527897 (Sprong et al.
  2006): homozygous CFD mutations, undetectable plasma factor D, absent alternative pathway activation and
  meningococcal disease, corrected by adding factor D. Not cached, so not quoted in the YAML; used for the
  description.
- PMID:20038603 abstract (Takahashi et al. 2010, Masp1/3-/- mice): circulating factor D stays as pro-Df
  without MASP-1/3. Mouse study; context only.

## Decisions

- Serine-type endopeptidase activity (10 rows, incl. IBA): ACCEPT; core MF.
- Serine-type peptidase activity (TAS, PMID:1374388): MODIFY → GO:0004252; the paper shows factor B
  cleavage, an internal bond.
- Complement activation (TAS, PMID:1374388): MODIFY → GO:0006957; the evidence is C3-dependent factor B
  cleavage, which is alternative-pathway specific.
- Complement activation, alternative pathway (5 rows) and zymogen activation (4 IDA rows): ACCEPT. Factor B
  is a proenzyme activated by the factor D cut.
- Proteolysis (IEA, TAS) and protein maturation (IBA): TOO_GENERAL, entailed by zymogen activation. The
  IBA node is not disputed.
- Extracellular region (10 rows): ACCEPT.
- Platelet alpha granule lumen, secretory granule lumen, ficolin-1-rich granule lumen (Reactome TAS):
  KEEP_AS_NON_CORE; storage/release contexts from granule proteomics, not the site of action.
- Extracellular exosome (2 HDA): KEEP_AS_NON_CORE; CFD entries in the supplementary datasets not checked.

## Limits

- No provider deep research; PANTHER data unreachable, so `just phylo` was not run and no IBA was overruled.
- No NEW rows proposed.


## Batch 92 Upgrade to COMPLETE (2026-12-31)
- Generated `CFD-phylo.yaml` against PANTHER 19.0 (`PANTHER:PTHR24271:SF54`, leaf `PTN002537020`, 10 steps below root `PTN008611740`), confirming that human `CFD` (`P00746`) retains the intact `His66`-`Asp114`-`Ser208` catalytic triad and `Asp202` S1 specificity pocket and is itself an experimental seed for `GO:0004252`, `GO:0005576`, and `GO:0051604` alongside one-to-one rodent orthologs (`P03953`, `P32038`).
- Cached and verified `Reactome:R-HSA-173736` (`Alternative complement activation`) directly [source: Reactome:R-HSA-173736 "Then Factor B binds to C3b. In the presence of Factor D, bound Factor B is cleaved to Ba and Bb. Bb contains the active site for a C3 convertase."].
- Generated and audited `CFD-deep-research-affinage.md` (`uniprot_accession: P00746`, 20 discoveries): high-value synthesis of C3bB exosite-driven activation and MASP-3 pro-factor D maturation, with `reference_review` noting coarse GO Slim molecular-function grounding (`GO:0140096`, `GO:0016787` instead of `GO:0004252`) and downstream rodent `Cfd-/-` C3a/C3aR tissue-injury phenotypes.
