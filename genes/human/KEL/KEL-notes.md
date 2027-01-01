# KEL review notes

Deep research was unavailable in this workspace because the only configured provider was `claude_code`.
This review uses the fetched UniProt/GOA record, the PANTHER phylogenetic context, Reactome and primary
papers cached for KEL.

Kell is a type II red-cell membrane glycoprotein in the M13 neprilysin-related family. The central
biochemical paper expressed soluble wild-type and catalytic-mutant Kell and showed that only wild-type
s-Kell specifically cleaved big endothelin-3 at the Trp21-Ile22 processing site
[source: PMID:10438732 "wild-type s-Kell, but not the control mutant protein, specifically cleaved big endothelin-3"]. K2 is the catalytically active common antigen; K1 traffics to the cell surface but
has impaired catalysis [source: PMID:15769748 "although both antigens are expressed at the cell surface, Kell K1 protein is shown to be inactive"].

The plasma-membrane rows are supported by the red-cell Kell/Kx complex literature and UniProt's type II
membrane curation. XK is disulfide-linked to Kell in red-cell membranes [source: PMID:9593744 "A disulfide bond links Kell and XK red cell membrane proteins"], and an earlier purification paper identifies Kx and Kell
as subunits of a disulfide-linked red-cell surface complex [source: PMID:7737196 "Kx and Kell proteins are two subunits expressed as a complex hold by disulfide bond(s) at the red cell surface"]. The many high-throughput
generic protein-binding rows are therefore not false as interactions, but GO:0005515 itself is not
functionally informative.
