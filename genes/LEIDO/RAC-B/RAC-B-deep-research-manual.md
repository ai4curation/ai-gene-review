# Manual deep research for RAC-B

Automated Falcon/Perplexity deep research was unavailable for this review, so
the synthesis below was assembled from the seeded UniProt record and the
cached primary abstracts.

Sanchez et al. identified `rac-B` as one of five clustered *Leishmania donovani*
genes that may encode signal-transduction receptors. They sequenced `rac-A`
and `rac-B`, and both encoded the same overall receptor adenylate cyclase
architecture: a long N-terminal hydrophilic/extracellular region, an
intervening transmembrane segment, and a C-terminal domain similar to
eukaryotic adenylate cyclase catalytic domains [PMID:7615561].

The key functional distinction is between RAC-A and RAC-B. RAC-A functioned as
an adenylate cyclase when expressed in *Xenopus* oocytes, but RAC-B showed no
detectable catalytic activity in the same system. Co-expressing the two
proteins reduced RAC-A adenylate cyclase activity, which led the authors to
suggest that RAC-A and RAC-B interact in the membrane [PMID:7615561].

The UniProtKB/Swiss-Prot Q25263 record still carries EC 4.6.1.1 and
Rhea:RHEA:15389 for ATP-to-3',5'-cAMP cyclization. Given the direct negative
RAC-B result in the Sanchez et al. abstract, this review treats the EC/Rhea
activity as an over-annotation rather than an established function. The later
phagolysosome-condition cAMP study likewise refers to two promastigote-stage
membrane-bound receptor adenylate cyclases, LdRAC-A and LdRAC-B, but says that
LdRAC-A appeared to be the major cAMP generator after that exposure
[PMID:28268199].

`rac-A` and `rac-B` transcripts are developmentally restricted: they are found
in the insect-stage parasite rather than the mammalian-host stage
[PMID:7615561]. RAC-B is in PTHR43081/PTHR43081:SF1, but the seeded
*L. donovani* GOA snapshot contains no GO-Central IBA rows. Because PTHR43081
contains active bacterial, euglenid and trypanosomatid cyclases as well as the
experimentally inactive RAC-B paralog, any future PAINT propagation to
Leishmania RAC-B-like branches should inspect the Sanchez et al. result before
placing standalone adenylate cyclase activity on those members.
