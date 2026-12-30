# PAK5 curation notes

- Reviewed PAK5 as the PANTHER PTHR45832 group-II PAK5 branch, together with PAK4 and PAK6.
- The automated Falcon/Perplexity deep-research route was unavailable in this checkout, so manual curation used the cached GOA references, the Swiss-Prot record, Reactome entries and the existing PTHR45832 PAINT review.
- Bare `GO:0005515` protein-binding rows were kept as separate GOA rows with their original WITH/FROM partners and removed by the repository protein-binding policy rather than collapsed.
- PAK5 is a group-II serine/threonine kinase that acts in cytoplasmic RHO-effector events and shuttles to mitochondrial and nuclear pools; the HPA nucleoplasm and nuclear-membrane rows were left undecided because the cached evidence supports nucleus in general but not those subcompartments.
- The root PAINT kinase, cytoplasm and intracellular-signal-transduction assertions were kept, while the `PTN000685129` starvation-response assertion was left undecided after the generated PANTHER tree extract confirmed that PAK5 falls below that seed MRCA.
- The mouse-ortholog synapse transfer was left undecided pending the source paper for human PAK5 or a well-supported ortholog-specific neuronal localization.
- PAK5 localizes to mitochondria and antagonizes apoptosis by phosphorylating BAD on Ser112 [PMID:12897128 "Third, Pak5 prevents apoptosis induced by camptothecin and C2-ceramide by phosphorylating BAD on Ser-112 in a protein kinase A-independent manner"].
- PAK5 localization is regulated by mitochondrial targeting, nuclear export, and nuclear localization sequences, and mitochondrial PAK5 is required for its anti-apoptotic effect [PMID:16581795 "These results show that Pak5 shuttles from mitochondria to the nucleus and that the mitochondrial localization of Pak5 is vital to its effects on cell survival"].
- PAK5 can phosphorylate and activate RAF1 and form a tight cellular complex with RAF1 [PMID:18465753 "we tested the ability of group II PAKs (PAKs 4-6) to control serine 338 phosphorylation"].
- PAK5 binds MARK2 through the catalytic domains and suppresses MARK2 phosphorylation of tau, linking PAK5 to microtubule and actin organization [PMID:16014608 "Here we report that MARK2 is negatively regulated by PAK5, a neuronal member of the p21-activated kinase family"].
- PAK5 can interact with RhoD and RhoH as well as CDC42, with different Rho proteins redirecting its subcellular targeting [PMID:17064668 "We also observed that PAK5 interacts with RhoD and RhoH in addition to Cdc42"].
- PAK5 and activated PAK4 phosphorylate p120-catenin/CTNND1 at serine 288 in vitro [PMID:20564219 "Both Pak5 and constitutively active Pak4, the founding member of the Group B Paks, directly phosphorylate p120 in vitro"].
