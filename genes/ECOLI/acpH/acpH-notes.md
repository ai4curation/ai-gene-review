# acpH (P21515, b0404) notes

## Provenance and data availability (2026-12-09)

- `just fetch-gene ECOLI acpH`: UniProt, GOA (6 rows) and review stub fetched.
- Deep research: `just deep-research-falcon ECOLI acpH --fallback perplexity-lite` failed.
  Falcon returned "403 Failed to authenticate"; the perplexity-lite fallback returned
  HTTP 401 "insufficient_quota". A cyberian (Claude Code) run was then started; see the
  end of this file for its outcome.
- `just fetch-fitness ECOLI acpH` failed: no FEBA data source was reachable.
- `just phylo` was unavailable (no PANTHER 19.0 release cache); no IBA row is overruled.
- Literature checked: PMID:4290442, PMID:16107329, PMID:17198382, PMID:20064615,
  PMID:20047918, PMID:2168383, PMID:11583992, PMID:6317688, PMID:2842294 (PubMed searches
  "acyl carrier protein phosphodiesterase" and "acpH AND acyl carrier protein
  phosphodiesterase").

## Function

AcpH removes the 4'-phosphopantetheine (4'-PP) prosthetic group from holo-ACP
[source: PMID:17198382 "AcpH hydrolyzes the link between 4'-phosphopanthetheine and the serine-36 side chain of acyl carrier protein (ACP)."]. The gene was identified as yajB
[source: PMID:16107329 "is encoded by a gene (yajB) of previously unknown function that we have renamed acpH"]. It is not essential but is needed for prosthetic group turnover
[source: PMID:16107329 "phosphodiesterase activity is not essential for growth, although it is required for turnover of the ACP prosthetic group in vivo"]. It is Mn2+-dependent and a
non-canonical HD-family enzyme [source: PMID:17198382 "AcpH requires Mn2+ for activity"].

An earlier purified "ACP phosphodiesterase" (PMID:2168383) was attributed to acpD, which
turned out to be the azoreductase AzoR [source: PMID:11583992 "the acpD gene product is not acyl carrier protein phosphodiesterase but an azoreductase"].

## Metabolic model (iML1515) assignment

iML1515 (Monk et al. 2017, PMID:29020004; not cached here) gives b0404 as the sole gene for
seven reactions named "Fatty-acyl-ACP hydrolase": FA80ACPHi, FA100ACPHi, FA120ACPHi,
FA140ACPHi, FA141ACPHi, FA160ACPHi and FA161ACPHi. Each has the form
`acyl-ACP + H2O -> ACP + free fatty acid + H+` (e.g. FA160ACPHi
`palmACP + h2o -> ACP + hdca + h`). Here `ACP` is holo-ACP, so this is a thioesterase
reaction: it cuts the acyl thioester and leaves the prosthetic group on the protein.
(Reaction equations and rules were read from the BiGG iML1515 JSON in the local
gem-reaction-alignment cache.)

**Verdict: the assignment is wrong.** None of the seven model reactions is supported.

- AcpH attacks the other bond. It cleaves the phosphodiester between 4'-PP and Ser36,
  producing apo-ACP, not holo-ACP [source: PMID:17198382 "AcpH hydrolyzes the link between 4'-phosphopanthetheine and the serine-36 side chain of acyl carrier protein (ACP)."];
  [source: PMID:2168383 "catalyzes the hydrolytic cleavage of the 4'-phosphopantetheine residue from ACP, with the generation of apo-ACP"].
- AcpH does act on acyl-ACPs [source: PMID:16107329 "The purified enzyme has been shown to cleave acyl-ACP species with acyl chains of 6-16 carbon atoms"]. With an acylated substrate, the
  ortholog releases the acyl group still bound to 4'-PP [source: PMID:20064615 "PaAcpH hydrolyzes and releases the 4'-phosphopantetheinyl group-linked products from a multidomain polyketide synthase, demonstrating that the enzyme is fully capable of hydrolyzing acylated ACP substrates"]. So the products from palmitoyl-ACP would be apo-ACP + S-palmitoyl-4'-PP, not
  holo-ACP + palmitate. I found no report that AcpH hydrolyses the acyl thioester.
- The correct reaction is RHEA:20537 (EC 3.1.4.14), holo-[ACP] + H2O = apo-[ACP] +
  (R)-4'-phosphopantetheine + H+, as in UniProt [source: file:ECOLI/acpH/acpH-uniprot.txt "Converts holo-ACP to apo-ACP by hydrolytic cleavage of the phosphopantetheine prosthetic group from ACP."]. An acyl-ACP version (acyl-ACP + H2O = apo-ACP +
  acyl-4'-phosphopantetheine) is also supported for C6 to C16 chains by PMID:16107329. That
  is the extent of the evidence: the abstract gives the chain-length range but no per-chain
  kinetics.
- iML1515 has no ACP phosphodiesterase reaction. Only the reverse direction is present:
  ACPS1 (`apoACP + coa -> ACP + pap`, AcpS). Adding the AcpH reaction would close the
  turnover cycle. The deletion grows normally [source: PMID:16107329 "grows normally"], so leaving
  it out would not change growth predictions.
- Removing b0404 from the FA*ACPHi reactions leaves them with no gene. Which E. coli
  thioesterase, if any, should carry them is outside this review and was not checked here.

## Annotation decisions

- GO:0008770 rows (IBA, IDA, IEA): ACCEPT. This is the core activity.
- GO:0006633 rows (IBA, IDA, IEA): KEEP_AS_NON_CORE. AcpH works on the pathway's carrier
  rather than catalysing a step, and the deletion has no growth phenotype. GO has no term
  for ACP prosthetic group turnover.
- 2026-12-19, after review of PR 8084: the absence of a process term was checked by walking
  the GO branch in OLS, not by keyword search. GO:0018215 protein phosphopantetheinylation
  (child GO:0018070) is the attaching direction only. None of the 48 children of GO:0036211
  protein modification process, and none of the children of GO:0035601 protein deacylation or
  GO:0051697 protein delipidation, covers removal of phosphopantetheine. GO:0031108
  holo-[acyl-carrier-protein] biosynthetic process (the AcpS half) has no catabolic
  counterpart, and GO:0051190 prosthetic group catabolic process means breakdown of the
  group, whereas AcpH releases 4'-phosphopantetheine intact. "protein dephosphopantetheinylation"
  is now a proposed_new_terms entry in the review. PMID:2168383 is now cited for the non-core
  call [source: PMID:2168383 "Although it has been postulated to play a role in the regulation of fatty acid synthesis, presently available evidence makes this unlikely"].
- No cellular component row was added. PMID:16107329 calls purified AcpH a soluble protein,
  which on its own is too thin to propose a NEW cytoplasm row.

## Deep research outcome

The cyberian fallback (`just deep-research ECOLI acpH --provider cyberian`) also failed,
after about 25 minutes: "Cyberian workflow failed: Server error '500 Internal Server Error'
for url 'http://localhost:3291/message'". No deep-research file exists for this gene. The
review rests on the cached publications listed above.
