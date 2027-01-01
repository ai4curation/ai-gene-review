# xoxF (I0JWN7), Methylacidiphilum fumariolicum SolV — notes

## 2026-11-21: initial review

Trigger: de Bary et al. 2026, Nat Commun 17:11837 (PMID:43058125), "Lanthanide-dependent
methanotroph thrives on radioactive promethium". The cached publication is abstract-only;
the full text was read from a PDF the user supplied (not cached in `publications/`).

### Literature search

No deep-research provider file was generated for this gene. Manual search instead:
PubMed query `Methylacidiphilum fumariolicum lanthanide` (2026-11-21) returned 18 PMIDs,
all cached: 43058125, 40626421, 38269599, 37074219, 34544276, 32913059, 32631865,
32369635, 32060650, 30954577, 30908783, 30308436, 30020281, 29524328, 29453257,
28488399, 25421364, 24034209. 32913059 (hydroxylamine oxidoreductases) and 34544276
(XoxF1 of *Methylacidimicrobium thermophilum* AP8) are not about this protein.

### Key findings

- SolV growth is strictly lanthanide-dependent and its MDH is a XoxF ortholog carrying a
  lanthanide cofactor in a homodimer [source: PMID:24034209 "lanthanides were essential as cofactor in a homodimeric MDH"]. Crystal structure with Ce(3+) and PQQ (PDB 4MAE).
- SolV has no gene for Ca-MDH [source: PMID:30020281 "strain SolV is strictly dependent on Ln, as it does not possess the gene for Ca-MDH"]. So the IEA `calcium ion binding` row
  (InterPro2GO from IPR017512, the MxaF/XoxF family signature) is wrong for this protein.
- Eu-grown SolV gives an Eu-containing MDH; structure PDB 6FKW, lower catalytic efficiency
  [source: PMID:29524328 "ICP-MS showed 70 % incorporation of Eu in the enzyme"].
- Activity across La to Lu: only the early lanthanides (La to Gd) give high activity
  [source: PMID:30020281 "only the earlier lanthanides (La-Gd) promote high MDH activity"].
- Am(3+) and Cm(3+) support growth without lanthanides [PMID:37074219].
- Pm-147 supports growth as the sole lanthanide; recombinant apo-XoxF (residues 1–34,
  the signal peptide, removed) reconstituted with Pm-147 and PQQ has activity between the
  Nd and Sm forms [source: PMID:43058125 "Reconstituted methanol dehydrogenase of the type XoxF-MDH displays Pm-dependent activity precisely between the neodymium and samarium variants"].
- Physiological electron acceptor is the XoxG–XoxJ fusion cytochrome cGJ [source: PMID:30954577 "XoxGJ functions as the direct electron acceptor of its corresponding XoxF-type MDH and can sustain methanol turnover"]. This supports GO:0052933 alcohol dehydrogenase
  (cytochrome c(L)) activity by direct assay, not just by Rhea mapping.
- In vitro substrate range includes C2–C6 primary alcohols (UniProt CC FUNCTION, from
  PMID:24034209); methanol Km 0.8 µM.
- Location: signal peptide 1–34 and periplasm (UniProt, curator inference); no TM segment,
  so the IEA `membrane` row is an over-propagated family mapping.

### Decisions

- Kept: periplasmic space, methanol catabolic process, GO:0052933 (IEA row, now also backed by the PMID:30954577 cytochrome cGJ assay; a separate NEW IDA row is not allowed because the term is already in GOA), GO:0016614.
- Removed: calcium ion binding (lanthanide, not Ca), membrane (soluble periplasmic).
- `oxidoreductase activity` (ARBA): TOO_GENERAL, entailed by GO:0052933.
- New: metal ion binding IDA (lanthanide; GO has no
  lanthanide term, re-used the `lanthanide ion binding` proposal from METEA/xoxF1),
  PQQ binding IDA (PMID:24034209 structure).

## 2026-11-21: evolved function vs. metal-site tolerance

Question raised: is Pm use a wild-type evolved function? The strain (wild-type SolV,
La-grown pre-cultures, one 60 h culture) and the protein (native sequence without its
signal peptide) are wild type, but Pm has no stable isotope and is virtually absent
from nature, so Pm use cannot have been selected for. The same holds for the synthetic
actinides Am and Cm. These results show the metal site accepts trivalent ions of
similar radius; the evolved cofactors are the early lanthanides (La–Nd). Caveats from
PMID:43058125 itself: Pm activity was measured on apo-enzyme reconstituted in vitro,
and the lanthanide-free control grew a little from La carried over from pre-cultures.

Change: the metal ion binding row and core function now rest on the native Ce-containing
enzyme (PMID:24034209, PDB 4MAE) and the UniProt cofactor note; the Eu and Pm papers are
reasons/context, not primary support.

## 2026-12-09: Eu(3+) moved back to the natural cofactor set

Correcting the 2026-11-21 entry above, which lumped Eu with Pm/Am/Cm as metal-site
tolerance. Europium is a naturally occurring lanthanide and the Eu case is in vivo
loading, not in vitro reconstitution: SolV grew exponentially on EuCl3 as its sole
rare-earth element and the Eu-MDH was purified from those cells
[source: PMID:29524328 "SolV exhibited exponential growth under these conditions"], with ~70 %
Eu per monomer by ICP-MS and a 1.4 Å structure (PDB 6FKW). UniProt curates Eu(3+) as a
COFACTOR with experimental evidence `{ECO:0000269|PubMed:29524328}`, in the same block as
La/Ce/Pr/Nd (`xoxF-uniprot.txt:97-98`). What is true of Eu is that it is a *suboptimal*
natural cofactor — more than 200-fold lower catalytic efficiency and a growth rate of
0.032 vs ≈0.085 h⁻¹ for La [PMID:29524328] — which is a different claim from "the site
tolerates it" [source: PMID:30020281 "The early Ln like La3+ and Pr3+ led to fast growth of strain SolV and high MDH activity while cultivation with Eu3+ was slower, albeit still exponential bacterial growth occurred, and this metal ion was able to produce an active MDH enzyme"]. The tolerance framing now covers only Pm (virtually absent from nature,
and its enzyme activity measured on reconstituted apo-enzyme) and the synthetic
actinides Am and Cm.

Also reconciled the two ranges that the 2026-11-21 entry used interchangeably. The
*activity* range is La–Gd [source: PMID:30020281 "only the earlier lanthanides (La-Gd) promote high MDH activity"]; La–Nd is the light set preferentially taken up and depleted in the
field, which is a separate observation. The review's `description` and
`core_functions[1]` now say which is which.

### Upstream: InterPro2GO defects recorded

Both REMOVEd IEA rows trace to one interpro2go line each on IPR017512, the family
signature that spans Ca-dependent MxaF and Ln-dependent XoxF enzymes, so they are now
recorded as `review.source_defects` (resource INTERPRO, slot interpro2go) rather than
only argued in `reason`:

- `IPR017512 → GO:0005509` calcium ion binding: REPOINT to GO:0046872 metal ion binding,
  which holds for both halves of the family. Not previously catalogued in
  `projects/INTERPRO/suspect_interpro_mappings.tsv`.
- `IPR017512 → GO:0016020` membrane: DELETE_ROW; the signature matches both
  membrane-associated and soluble periplasmic quinoprotein dehydrogenases, so it fixes no
  location. Already catalogued for METEA/xoxF1, PSEPK/pedE and PSEPK/pedH, so this is a
  recurring family-level defect.

The shared TSV is deliberately not edited here; it is a single-file shared cache and
belongs in its own PR.

### UniProt quotes made machine-checkable

The six `UniProt:I0JWN7` `reference_id`s are now `file:METFB/xoxF/xoxF-uniprot.txt`.
`resolve_local_source()` only resolves `file:` and `Reactome:` prefixes, so the previous
form was reported as unchecked, skipped the `uniprot_quote_*` policy checks and could not
carry `record_section`. This matters most for the GO:0016614 ACCEPT, whose only support
is a UniProt quote.
