# RH1 notes

## Session notes

- Seeded the review with `just fetch-gene PLAF7 RH1`, which fetched the current
  RH1_PLAF7 UniProt record, 15 QuickGO rows, and the missing GOA publications.
- Tried `just deep-research-falcon PLAF7 RH1 --fallback perplexity-lite`.
  Falcon failed because the wrapper could not resolve
  `templates/gene_research_go_focused.md` from the sparse checkout, and the
  Perplexity fallback was unavailable in this runtime. No provider output was
  produced, so this review was curated manually from the UniProt record and the
  cached primary papers.
- UniProt RH1_PLAF7 has no `DR   PANTHER` cross-reference, consistent with the
  PlasmoDB coverage survey's report that RH1 is outside PANTHER/PAINT. A useful
  candidate request would be an apicomplexan RBL/PfRh family covering PfRH1,
  PfRH2a/b, PfRH4, PfRH5 and orthologous Plasmodium reticulocyte-binding
  proteins, with host-cell receptor binding and rhoptry/apical localizations
  placed only on experimentally supported subfamilies.

## Literature synthesis

Rayner et al. identified P. falciparum PfNBP1/PfRH1 as an ortholog of P. vivax
RBP1, localized it to the invasive apical end of merozoites by
immunofluorescence, and found parasite-supernatant RH1 binding to an erythrocyte
surface receptor that is neuraminidase sensitive and trypsin resistant
[source: PMID:11733572 "PfNBP1 binds to a sialic acid dependent trypsin-resistant receptor on the erythrocyte surface that appears to be distinct from known invasion receptors."]. Follow-up expression work found strong strain variation
in the PfRH family, including low/mistargeted RH1 in 3D7 and T996 versus clear
apical RH1 in FCB1 [PMID:12228308].

Targeted disruption confirmed that RH1 is part of the sialic-acid-dependent
route: PfRh1-null parasites still invade, but switch toward more
neuraminidase-resistant receptor usage [PMID:15612925]. Gao et al. mapped the
erythrocyte-binding activity to RH1 region II and showed that antibodies against
the binding region inhibit invasion of RH1-expressing clones
[PMID:18617995].

Triglia et al. followed RH1 processing and movement during invasion. Full-length
RH1 is cut in schizonts into 240 kDa and 120 kDa products, the processed products
move with the apicomplexan moving junction rather than a metazoan bicellular
tight junction, and the transmembrane 120 kDa product is further cleaved during
invasion [PMID:19614665]. Baker et al. had already shown in a heterologous assay
that PfROM4 and PfROM1 can cleave RH1-family transmembrane substrates
[PMID:17040128].

RH1 receptor engagement now appears to trigger signalling rather than simply
anchor the merozoite. Invasion-blocking monoclonal antibodies against the RH1
binding region allow attachment and reorientation but reduce the parasite Ca2+
signal; the loss of that signal prevents EBA175 discharge and moving-junction
formation [PMID:24280897]. Proximity/FRET work later put a subset of RH1
products close to AMA1 during junction formation [PMID:32452132].

The heparin row is real but peripheral. Kobayashi et al. found that native RH1
binds a heparin column with high salt-elution strength among DBL/RBL ligands
[PMID:24212193], but the paper treats heparin as a soluble
sulfated-polysaccharide inhibitor of apical ligand function. It does not
identify heparin as RH1's physiological receptor.

The mitochondrial NAS row traces to a genome-wide coiled-coil vaccine-peptide
screen that used in-silico localization predictors and explicitly warned that
these predictions were provisional [PMID:17653272]. The RH1-specific
immunolocalization, topology and receptor-binding literature contradict a
mitochondrial assignment.
