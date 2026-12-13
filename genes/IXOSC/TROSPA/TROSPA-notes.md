# TROSPA notes

## Manual research

Automated Falcon deep research was unavailable in this checkout, and the configured
Perplexity fallback was unavailable from `deep-research-client`; this note records
the manual literature read for the TROSPA review.

TROSPA was cloned from *Ixodes scapularis* as a gut receptor for *Borrelia
burgdorferi* outer surface protein A. Pal et al. reported that OspA "specifically
bound to TROSPA" and that antibody blockade or RNAi knockdown of TROSPA reduced
*B. burgdorferi* adherence to the tick gut, colonization of the vector, and
transmission to the mammalian host [PMID:15537536, abstract].

The current GOA seed contains a single UniProtKB-SubCell IEA to plasma membrane,
based on the reviewed UniProt entry's `Cell membrane` subcellular-location call.
That entry also records gut-specific expression and predominant localization in
the intercellular spaces and on the luminal surface of the gut, with no clear
transmembrane domain or signal sequence predicted in the 161 aa protein
[file:genes/IXOSC/TROSPA/TROSPA-uniprot.txt]. The exact membrane topology is
therefore unresolved: plasma membrane was kept as a non-core UniProtKB-SubCell
row, but the core OspA-binding function is localized only to a surface-accessible
midgut site.

OLS4 confirmed that `UBERON:0001045` is `midgut`, while `UBERON:0001555` is
`digestive tract`; this review uses the more specific midgut term because the
primary TROSPA study and UniProt record both place TROSPA in the tick gut.

The direct molecular function captured here is OspA binding. I did not add a
biological-process annotation for *B. burgdorferi* adherence, colonization or
transmission because the paper shows the pathogen exploits TROSPA to persist in
the vector; it does not establish a native tick process executed by TROSPA.
