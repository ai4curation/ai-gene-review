# SOX6 review notes

Manual SOXD review for PTHR45789. Automated deep research through the Perplexity
recipe was unavailable in this checkout, so the review uses the fetched GOA rows,
the cached SOX6 UniProt record, cached publication abstracts, Reactome summaries,
the PTHR45789 member inventory, and existing SOX-family reviews.

Key evidence:

- Human SOX6 is a SOXD HMG-box transcription factor. UniProt summarizes its
  SOX5/SOX9 cooperation in overt chondrogenesis and also curates nuclear and
  mouse-inferred cytoplasmic localization.
- PMID:21262861 directly links human SOX6 to SHOX: "Co-immunoprecipitation
  assays confirmed the existence of the SHOX-SOX5 and SHOX-SOX6 interactions
  in human cells" and maps the interaction to the SOX6 HMG domain.
- PMID:21401405 assayed SOX5/SOX6/SOX9 co-transfection in human MSCs, supporting
  enhanced chondrogenesis by the trio but not an individual SOX6-only
  transforming-growth-factor-beta response.
- PMID:32442410 is abstract-only; it supports SOX6 neurodevelopmental
  involvement and reports that two HMG-domain disease variants "abolish SOX6
  transcriptional activity in vitro", but the cached abstract does not verify
  the homodimerization assay behind the GO:0042803 row.
- PMID:20081117 supports a non-core cardiac progenitor differentiation role:
  Sox6 protein decreases after miR-1/miR-499 transfection and "knockdown of Sox6
  strongly induced myogenic differentiation."
- The cached Reactome R-HSA-5626938 summary names SOX6 beta-catenin binding and
  repression of Cyclin D1 transcription in pancreatic cells, but it does not
  expose text for the GO:0005654 nucleoplasm compartment.

Row-level decisions:

- Keep the sequence-specific Pol II transcription-factor rows as core.
- Remove the bare GO:0005515 SHOX row under the protein-binding policy while
  retaining the SHOX evidence for the chondrogenic enhancer model.
- Remove cartilage condensation because the curated SOX5/SOX6 function starts
  after precartilaginous condensation.
- Keep neural and cardiac developmental process rows as non-core where the
  evidence is plausible; mark muscle-organ development and the TGF-beta-response
  import as unsupported over-annotations.
