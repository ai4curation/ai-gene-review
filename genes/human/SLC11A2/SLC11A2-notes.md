# SLC11A2 curation notes

`just deep-research-perplexity-lite human SLC11A2` was attempted for this review but
the local provider registry only exposed `claude_code`, so the literature synthesis
below is manual and limited to the cached primary publications, UniProt text and
Reactome event summaries used by the seeded rows.

SLC11A2/DMT1 is the broadly expressed proton-coupled divalent-metal symporter. It
supports core ferrous-iron uptake at the apical membrane of enterocytes and export
of transferrin-cycle iron from endosomes. PMID:39824808 directly assayed purified
human DMT1 and NRAMP1, showing Mn2+ and Fe2+ uptake into proteoliposomes and
metal-coupled H+ flux. Earlier isoform work established apical/endosomal routing:
PMID:12475959 reports that GFP-tagged DMT1A localizes to late endosomes and
lysosomes, GFP-tagged DMT1B localizes to early endosomes, and both localize to the
apical plasma membrane in polarized MDCK cells.

DMT1 can transport a broad range of divalent metals in experimental systems.
PMID:12662899 supports pH-dependent Cd2+ transport by human Nramp2; PMID:12127992
supports H+-dependent Pb2+ transport by DMT1 expressed in yeast and higher Pb uptake
in DMT1-overexpressing HEK293 cells; PMID:12734107 supports DMT1-dependent apical
Cu1+ uptake in Caco-2 cells; and PMID:17109629/PMID:39824808 support Fe2+, Mn2+,
Co2+, Cd2+, Ni2+ and Zn2+ transport biophysically. Fe2+ and Mn2+ are the core
physiological substrates; the toxic-metal and non-iron uptake rows are retained only
as non-core transport activities unless they are generic parents or simple metal
binding rows.

Several SLC11A2 rows rest on localization screens. The 2014 Wolff et al. abstract
supports DMT1 in the mitochondrial outer membrane, but the NK-cell membrane proteome
(PMID:19946888), the lysosomal membrane proteome (PMID:17897319) and the HPA
mitochondrion row from GO_REF:0000052 do not identify SLC11A2 in the cached abstract.
Those rows are left unresolved unless an independent cached primary paper directly
supports the same compartment.

## 2026-12-14: RHEA:71195 zinc:proton symport term request

The RHEA-to-GO gap-fill set (`projects/RHEA/rhea2go.sssom.yaml`) lists RHEA:71195
(Zn(2+)(out) + H(+)(out) = Zn(2+)(in) + H(+)(in)) as NoTermFound, with best broader
term GO:0005385 and a suggested name 'zinc:proton symporter activity'. SLC11A2 carries
the reaction in UniProt, for isoforms 2 and 3 only:
[source: file:human/SLC11A2/SLC11A2-uniprot.txt "Reaction=Zn(2+)(out) + H(+)(out) = Zn(2+)(in) + H(+)(in);"],
with ECO:0000269 evidence from PubMed:17109629 and PubMed:22736759.

The DMT1 zinc evidence is weak and partly contradictory:

- Illing et al. measured transport with radiotracer and PhenGreen SK fluorescence and
  ranked zinc far below iron [source: PMID:22736759 "Cd(2+) > Fe(2+) > Co(2+), Mn(2+) ≫ Zn(2+), Ni(2+), VO(2+)"],
  and concluded [source: PMID:22736759 "we predict that DMT1 should contribute little if at all to the absorption or uptake of zinc"].
- The earlier oocyte study of the same isoforms did not see zinc transport
  [source: PMID:17109629 "Zn2+ also evoked large currents; however, the zinc-evoked current was accounted for by H+ and Cl- conductances and was not associated with significant Zn2+ transport."].

Decision: the term is proposed in `proposed_new_terms` (parent GO:0015295 solute:proton
symporter activity; exactMatch RHEA:71195), because the reaction class is real (ZntB-type
bacterial Zn2+:H+ symport) and has no GO term. No NEW annotation to the proposed term is
made for SLC11A2: per the promiscuous-activity guidance, a low-selectivity in vitro
activity with a predicted negligible physiological role would be over-annotation. No
existing row is affected (SLC11A2 has no zinc transporter row; GO:0015295 IDA from
PMID:17109629 rests on Fe2+ symport, and stays ACCEPT).

### Gap check (go-ontology go-edit.obo, origin/master 1fa35227b, 2026-12-08)

Stanza-level regex search over the snapshot (`stanza_grep.py`, a stanza-aware search,
since obo-grep.pl was not installed in this session):

- `RHEA:71195`: 0 hits.
- `name:` matching zinc with antiport/symport/uniport/transmembrane transporter:
  GO:0000006, GO:0000007, GO:0005385, GO:0015341, GO:0022883, GO:0140412, GO:0140413,
  GO:0140826; none is a Zn2+:H+ symporter.
- `def:` containing Zn2+(out) with H+(out): only GO:0015341 and GO:0140826, both antiport
  (H+(out) + Zn2+(in) = H+(in) + Zn2+(out)).
- metal/cation `:proton symporter` names: none live (GO:0015335 heavy metal ion:hydrogen
  symporter activity is obsolete, "represents a gene product and not a molecular function").
- Positive control: `^id: GO:0140826$` returns zinc:proton antiporter activity with its
  xrefs RHEA:28839 and RHEA:72627, so the search reads the file correctly.
