# C. glabrata MT-II notes

## Scope

The P15114 entry represents C. glabrata MT-II-family metallothioneins, including the MT-II
and MT-IIB loci in strain CBS 138. The current GOA file has three direct CGD rows from
Mehra et al. 1989 and three later no-data root rows. The UniProt flat file has no PANTHER
cross-reference, the fetched gene has no PANTHER family, and CANGA has no PAINT IBA rows in
GOA.

## Primary evidence

- Mehra et al. 1989 cloned and sequenced MT-II, determined part of the protein sequence,
  showed that the isolated protein lacks only its initiator methionine, found Cu(I)-thiolate
  fluorescence, and estimated nearly 10 Cu(I) ions bound per MT-II molecule
  [PMID:2584191].
- The same 1989 paper reported copper-dose-dependent induction of both MT-I and MT-II mRNA
  and induction of both genes by silver but not cadmium [PMID:2584191].
- Mehra et al. 1992 disrupted amplified MT-IIa and single-copy MT-IIb loci. Deleting the
  amplified MT-IIa locus reduced the CuSO4 IC50 from 7 mM to about 1 mM, deleting MT-IIb
  reduced it further to 0.1 mM, and the authors purified MT-IIb protein from a strain with
  intact MT-IIb but deleted MT-IIa [PMID:1339367].
- Mehra et al. 1988 showed that copper salts stimulate production of two
  metallothionein-like C. glabrata polypeptides, while cadmium salts instead stimulate
  gamma-glutamyl peptide synthesis [PMID:3194392].

## Annotation decisions

- `GO:0005507 copper ion binding`: accept. Purified MT-II is a Cys-rich protein with
  Cu(I)-thiolate fluorescence and about ten bound Cu(I) equivalents.
- `GO:0003674 molecular_function` ND: remove as stale because the same GOA file carries an
  older direct copper-binding annotation and the 1989 primary paper identifies that
  molecular function.
- `GO:0071280 cellular response to copper ion`: modify to `GO:1990880 cellular
  detoxification of copper ion`. The MT-IIa/MT-IIb disruption series assigns the high
  CuSO4 resistance of the amplified strain to MT-II copies, copper salts stimulate
  production of MT-I/MT-II-like polypeptides, and the GO replacement is a GO:0071280
  descendant.
- `GO:0008150 biological_process` ND: remove as stale because the 1992 disruption paper
  demonstrates a protein-level role for MT-II genes in copper resistance.
- `GO:0071292 cellular response to silver ion`: mark over-annotated. MT-II is
  silver-inducible, but transcript induction alone does not show direct silver binding by
  MT-II or an MT-II silver-tolerance phenotype.
- `GO:0005575 cellular_component` ND: accept as a true direct-evidence gap. Searches of the
  cached MT-I/MT-II papers and the UniProt record found biochemical protein purification,
  sequencing, copper binding, RNA induction, and copper-resistance assays, but no direct
  subcellular localization experiment for MT-II.
