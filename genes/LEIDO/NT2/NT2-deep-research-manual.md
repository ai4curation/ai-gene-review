# LEIDO NT2 manual deep research

Automated Falcon and Perplexity-lite deep research were unavailable on
2026-12-07, so this manual note summarizes the local primary sources and the
Swiss-Prot record for *Leishmania donovani* NT2.

## Functional identity

NT2/LdNT2 (UniProtKB:Q9NBV4) is an SLC29/equilibrative nucleoside transporter
family protein. Carter et al. cloned `LdNT2` from an *L. donovani*
inosine/guanosine transport mutant by functional rescue, restoring inosine and
guanosine uptake and formycin B sensitivity to the mutant. They also expressed
`LdNT2` cRNA in *Xenopus laevis* oocytes, which was sufficient to confer inosine
and guanosine uptake, establishing that the NT2 gene product itself carries the
transport activity [PMID:10783393].

Stein et al. compared the three L. donovani equilibrative-nucleoside-transporter
family members, NT1.1, NT1.2, and NT2, in *Xenopus* oocytes. Their abstract
reports that all three are electrogenic in the presence of their cognate
nucleoside ligands, unlike mammalian equilibrative nucleoside transporters, and
the UniProt catalytic-activity lines curate NT2 as an inosine:H+ and
guanosine:H+ symporter [PMID:12835315; file:genes/LEIDO/NT2/NT2-uniprot.txt].

## Mutagenesis and substrate specificity

Arastu-Kapur et al. tested residues Asp389 and Arg393 in predicted
transmembrane domain 8 by transfecting mutant `ldnt2` constructs into
`Delta ldnt2` parasites. Several substitutions caused large losses of transport
activity while some mutant proteins still reached the parasite surface or
flagellum, showing that these residues affect transporter function or membrane
targeting rather than only global folding [PMID:12807872].

Follow-up suppressor analysis isolated second-site mutations that restore
inosine transport to the inactive D389N mutant, especially N175I, and placed
Asn175 and Asp389 in proximity in a transporter model [PMID:15501825].
Sequencing the original FBD5 transport mutant then showed compound
heterozygous `ldnt2` point mutations: one S189L allele that impaired surface
targeting and one truncation before transmembrane domain 8 [PMID:16464630].

## Genetics and localization

Liu et al. replaced the `LdNT1` and `LdNT2` loci singly and together in
*L. donovani*. The `Delta ldnt2` lesion reduced inosine transport, identified
xanthosine as an LdNT2 ligand, and increased formycin B resistance, while the
single and double transporter knockouts remained viable on other purine sources
and in macrophage infection models [PMID:17050001].

The UniProt record curates Q9NBV4 at the cell membrane and flagellum/cilium
from the GFP-tagging and mutant-transporter papers, and its feature table
places LdNT2 among multi-pass membrane proteins with several predicted
transmembrane helices [file:genes/LEIDO/NT2/NT2-uniprot.txt].
