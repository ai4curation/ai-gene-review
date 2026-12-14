# PTHR43442 SF2 membership

PANTHER 19.0 places both descendants of PTN001359226 (Caenorhabditis) in SF2. The table pairs the release tree identifiers with the current UniProtKB PANTHER and Pfam cross-references, retrieved on 2026-12-14.

| Node | Leaf | Release subfamily | UniProtKB | Current PANTHER subfamily | Pfam domains |
| --- | --- | --- | --- | --- | --- |
| PTN001359226 | PTN000176113 | PTHR43442:SF2 | Q23673 | PTHR14690:SF0 | PF00004 AAA |
| PTN001359226 | PTN001359227 | PTHR43442:SF2 | A8WP31 | PTHR14690:SF0 | PF00004 AAA; PF00612 IQ |

Sources: the PANTHER 19.0 release tree and [Q23673](https://rest.uniprot.org/uniprotkb/Q23673.json) and [A8WP31](https://rest.uniprot.org/uniprotkb/A8WP31.json) UniProtKB records. Neither leaf is a PAINT seed for GO:0046316 or GO:0019521.

To reproduce the comparison, open PTHR43442 in the PANTHER 19.0 release tree and list the leaves below PTN001359226. For each linked UniProtKB JSON record, read the entries in `uniProtKBCrossReferences` with `database` equal to `PANTHER` or `Pfam`. The `id` gives the current subfamily or domain accession.
