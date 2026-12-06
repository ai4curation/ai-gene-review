# C. glabrata MT-I notes

## Scope

MT-I is the single-copy C. glabrata type 9 metallothionein encoded by CAGL0D01265g. The
current GOA file has only direct CGD rows from Mehra et al. 1989 plus a
cellular-component ND row; the UniProt flat file has no PANTHER cross-reference, the
fetched gene has no PANTHER family, and CANGA has no PAINT IBA rows in GOA.

## Primary evidence

- Mehra et al. 1989 cloned and sequenced C. glabrata MT-I and MT-II, showed that purified
  MT-I lacks only the initiator methionine, found that fluorescence spectroscopy indicated
  Cu(I)-thiolate bonds, and estimated 11-12 Cu(I) ions bound per MT-I molecule
  [PMID:2584191].
- The same 1989 study reported copper-dose-dependent induction of MT-I and MT-II mRNA and
  silver, but not cadmium, induction of both genes [PMID:2584191].
- Mehra et al. 1992 disrupted the amplified MT-IIa and single-copy MT-IIb loci and reported
  that the residual CuSO4 resistance of the double MT-II deletion strain was attributable
  to MT-I [PMID:1339367]. That mutant result supports an MT-I contribution to cellular
  copper resistance rather than just a copper-induced transcript.
- Mehra et al. 1988 showed that copper salts stimulate production of two
  metallothionein-like C. glabrata polypeptides, while cadmium salts instead stimulate
  gamma-glutamyl peptide synthesis [PMID:3194392].

## Annotation decisions

- `GO:0005507 copper ion binding`: accept. Purified MT-I contains abundant Cys-X-Cys motifs,
  shows Cu(I)-thiolate fluorescence, and binds about 11-12 copper(I) equivalents.
- `GO:0071280 cellular response to copper ion`: modify to `GO:1990880 cellular
  detoxification of copper ion`. MT-I is copper inducible, the residual CuSO4 resistance
  of an MT-II deletion strain is attributable to MT-I, copper salts stimulate production of
  MT-I/MT-II-like polypeptides, and the GO replacement is a GO:0071280 descendant.
- `GO:0071292 cellular response to silver ion`: mark over-annotated. MT-I is
  silver-inducible, but transcript induction alone does not show direct silver binding by
  MT-I or an MT-I silver-tolerance phenotype.
- `GO:0005575 cellular_component` ND: accept as a true direct-evidence gap. Searches of the
  cached MT-I/MT-II papers and the UniProt record found biochemical protein purification,
  sequencing, copper binding, RNA induction, and copper-resistance assays, but no direct
  subcellular localization experiment for MT-I.
