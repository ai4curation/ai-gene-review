# CHUK (IKK-alpha, IKK1; UniProt O15111) curation notes

## Research method

No deep-research provider keys were available, so no `CHUK-deep-research-<provider>.md`
file exists. The literature summary below was assembled by hand from PubMed / NCBI
eutils searches (queries: "Senftleben IKKalpha NF-kappaB2 processing", "IKKalpha
kinase-independent epidermis keratinocyte differentiation", "Anest IKKalpha histone H3",
"Hoshino IkappaB kinase-alpha interferon-alpha TLR7 9", "IKKalpha macrophage resolution
inflammation", "IKKalpha controls formation of the epidermis independently of
NF-kappaB", "Polley structural basis activation IKK1") plus the papers already cited
in GOA. QuickGO was used to inspect the rat (G3V926) and mouse (Q60680) annotations
that feed the Ensembl Compara (GO_REF:0000107) and ISS rows. `just phylo` could not be
run (the PANTHER release cannot be fetched here), so IBA rows were judged without the
tree extract.

## Identity and structure

- Ser/Thr kinase of the IKK subfamily; N-terminal kinase domain, leucine zipper,
  helix-loop-helix and C-terminal NEMO-binding region (UniProt DOMAIN comment).
- Activation-loop Ser176/Ser180 phosphorylation activates it; NIK preferentially
  phosphorylates IKK-alpha over IKK-beta [source: PMID:9520446 "NIK preferentially phosphorylates IKK-alpha over IKK-beta, leading to the activation of IKK-alpha kinase activity"].
- Cryo-EM / crystal structures of human IKK1 dimers and hexamers; the hexamer
  interface is needed for p100 processing [source: PMID:27851956 "the surface that supports hexamer formation is critical for IKK1-dependent cellular processing of p100 to p52, the hallmark of non-canonical NF-κB signaling"].

## IkappaB kinase activity and the canonical IKK complex

- Identified as a NIK-interacting kinase that phosphorylates IkBa on Ser32/Ser36
  [source: PMID:9244310 "CHUK specifically phosphorylates IkappaB-alpha on both serine 32 and serine 36"].
- Co-purified with IKK-beta in the cytokine-inducible IKK signalsome
  [source: PMID:9346484 "Two components of the IKK signalsome, IKK-1 and IKK-2, were identified as closely related protein serine kinases"]; [source: PMID:9252186 "A component of IKK was molecularly cloned and identified as a serine kinase"].
- IKK-alpha has much lower activity toward IkBa than IKK-beta [source: PMID:10747982 "IKKbeta has a 10-20-fold higher level of kinase activity for IkappaBalpha than does IKKalpha"] and is dispensable for cytokine-induced IkB degradation in mouse cells
  [source: PMID:10195896 "IKKalpha was not required for activation of IKK and degradation of IkappaB by proinflammatory stimuli"]. So CHUK is a genuine catalytic subunit of the
  canonical IKK complex, but IKK-beta carries most of the canonical IkB kinase load.

## Non-canonical (alternative) NF-kappaB: the IKK-alpha-specific core function

- IKK-alpha is required for p100 (NFKB2) processing, B-cell maturation and secondary
  lymphoid organ formation, and preferentially phosphorylates p100 [source: PMID:11520989 "IKKalpha is required for B cell maturation, formation of secondary lymphoid organs, increased expression of certain NF-kappaB target genes, and processing of the NF-kappaB2 (p100) precursor"] [source: PMID:11520989 "IKKalpha preferentially phosphorylates NF-kappaB2, and this activity requires its phosphorylation by upstream kinases, one of which may be NF-kappaB-inducing kinase (NIK)"].
- NIK drives site-specific phosphorylation and ubiquitination of p100 [source: PMID:11239468 "NIK induces p100 processing by stimulating site-specific phosphorylation and ubiquitination of this precursor protein"].
- Negative feedback: IKK-alpha phosphorylates and destabilizes NIK [source: PMID:20501937 "phosphorylation of NIK by IKKalpha destabilized NIK"].
- The functional unit here is a NIK-activated IKK-alpha homodimer, not the
  NEMO-containing canonical complex (UniProt FUNCTION; Reactome "active NIK:p-IKKA
  dimer" events).
- Note on GO: GO:0008384 "IkappaB kinase activity" is defined on IkappaB protein
  substrates. p100 carries a C-terminal IkB-like (IkBdelta) ankyrin domain and acts as
  an IkB for RelB, so the term covers the p100 reaction, but it does not distinguish the
  IKK-alpha-specific non-canonical substrate. Proposed as a child term (see review).

## Negative regulation of canonical NF-kappaB / inflammation

- IKK-alpha phosphorylates TAX1BP1 to assemble the A20 ubiquitin-editing complex
  [source: PMID:21765415 "IKKα therefore serves a key role in the negative feedback of NF-κB canonical signaling by orchestrating assembly of the A20 ubiquitin-editing complex to limit inflammatory gene activation"].
- In macrophages IKK-alpha accelerates RelA and c-Rel turnover and their removal from
  promoters [source: PMID:15858576 "IKKalpha contributes to suppression of NF-kappaB activity by accelerating both the turnover of the NF-kappaB subunits RelA and c-Rel, and their removal from pro-inflammatory gene promoters"].
- Consequence for review: CHUK both promotes and limits canonical NF-kB output; the
  "positive regulation of canonical NF-kappaB signal transduction" rows are true but
  partial, and are kept as non-core.

## Nuclear / chromatin roles

- Nuclear IKK-alpha is recruited with RelA to NF-kB-responsive promoters and mediates
  histone H3 phosphorylation [source: PMID:12789342 "IKK-alpha interacts with CREB-binding protein and in conjunction with Rel A is recruited to NF-kappaB-responsive promoters and mediates the cytokine-induced phosphorylation and subsequent acetylation of specific residues in histone H3"].
- Independent confirmation: direct in vitro H3 phosphorylation and loss of
  promoter-specific H3S10 phosphorylation in IKK-alpha-deficient cells [source: PMID:12789343 "NF-kappaB-regulated gene expression is suppressed by the loss of IKK-alpha and this correlates with a complete loss of gene-specific phosphorylation of histone H3 on serine 10"] [source: PMID:12789343 "IKK-alpha can directly phosphorylate histone H3 in vitro"].
- GOA has the nucleus location (EXP, PMID:12789342) but no histone kinase MF; GO:0035175
  histone H3S10 kinase activity is proposed as NEW.
- Also phosphorylates CREBBP, NCOA3 and FOXO3 (UniProt FUNCTION); not separately
  annotated here.

## Type I interferon (TLR7/9 in pDC; mouse)

- [source: PMID:16612387 "TLR7/9-induced IFN-alpha production was severely impaired in IKK-alpha-deficient plasmacytoid dendritic cells"] [source: PMID:16612387 "IKK-alpha associated with and phosphorylated IRF-7"]. Supports the IFN-alpha production / response to virus rows as
  non-core.

## Epidermis, skeletal and craniofacial morphogenesis (largely kinase-independent; mouse)

- Ikka-null mice: limb/skeletal patterning and keratinocyte proliferation and
  differentiation defects [source: PMID:10195896 "loss of IKKalpha interfered with multiple morphogenetic events, including limb and skeletal patterning and proliferation and differentiation of epidermal keratinocytes"].
- Not via IkB kinase activity or NF-kB [source: PMID:11287960 "the unique function of IKKalpha in control of keratinocyte differentiation is not exerted through its IkappaB kinase activity or through NF-kappaB"].
- Skeletal defects are secondary to failed epidermal differentiation
  [source: PMID:15071597 "Its kinase activity is required for lymphoid organogenesis and mammary gland development, whereas a kinase-independent activity is required for epidermal keratinocyte differentiation"].
- Mechanism proposed: nuclear IKK-alpha as a coregulator of Smad2/3 [source: PMID:18268325 "Cell-cycle exit and differentiation of suprabasal epidermal keratinocytes require nuclear IkappaB kinase alpha (IKKalpha), but not its protein kinase activity"].
- Human genetics: lethal fetal encasement (Cocoon syndrome) with loss of CHUK
  [source: PMID:20961246 "CHUK has an essential role in the development of skin epidermis and its derivatives, along with various other morphogenetic events"]; also BPS2
  (UniProt DISEASE).
- Curation decision: no NEW epidermis / keratinocyte differentiation BP row. The work
  CHUK does in the process is not established (kinase-independent, via a soluble factor
  or Smad2/3 co-regulation), and MGI itself annotates mouse Chuk only with
  acts_upstream_of_or_within skin development (QuickGO check). Raised as a question.

## Muscle

- Rat L6E9 myoblasts: IKK-alpha required for IGF-II-induced differentiation
  [source: PMID:11279241 "IKKalpha is required for IGF-II-dependent myoblast differentiation, whereas IKKbeta is not essential for this process"]. Supports the Ensembl-transferred
  striated muscle cell differentiation row as non-core.

## Rat IEP-derived Ensembl Compara rows

QuickGO shows the rat Chuk (G3V926) sources of the GO_REF:0000107 rows: skeletal muscle
contraction (IEP, PMID:15888549, IKK activation in contracting muscle), response to
xenobiotic stimulus (IEP, PMID:16331110), response to toxic substance (IEP,
PMID:12361703), response to acetate and to amino acid (IEP, PMID:17543437), response
to hydroperoxide (IEP, PMID:16028365), response to cholecystokinin (IDA,
PMID:12592100, IKK activation by CCK in pancreatic lobules). These record changes in
IKK level/activity, not a role of IKK-alpha in the response; marked over-annotated.
Protein-containing complex binding comes from rat IPI PMID:17419723 (NEMO
oligomerization in IKK assembly).

## Reference issues

- GO:0038061 non-canonical NF-kappaB signal transduction IDA PMID:26189595 (UniProt):
  the cached full text of this TAK1 ubiquitination paper reports only IKK-alpha/beta
  phosphorylation in TLR4 signalling and no p100 processing or IKK-alpha-specific
  non-canonical readout. The term is correct for CHUK on other evidence
  (PMID:11520989), so the row is accepted and the reference queried (CHECK).
- GO:0004672 protein kinase activity IDA PMID:20434986: the kinase assay used
  GST-IkBa(1-54) as substrate, so the row supports IkappaB kinase activity (MODIFY).
