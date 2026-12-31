# nmr-2 (worm, UniProtKB:G5EEH3) — Research & Curation Notes

## Core picture
- NMR-2 is the NR2-like pore subunit of the heteromeric NMR-1/NMR-2 NMDA receptor, co-expressed with NMR-1 in AVA/AVD/AVE/RIM/AVG/PVC interneurons.
- Direct activity: [source: PMID:18583134 "showed that like nmr-1, nmr-2 is required for in vivo NMDA-gated currents."]; memory of learned salt avoidance depends on NMR-1 and NMR-2.
- Expression in AVA/AVE positively regulated by FAX-1 [PMID:16183052].

## Key curation calls
- 17 rows (16 GOA + 1 NEW GO:0017146 NMDA complex part_of): 6 ACCEPT / 4 KEEP_AS_NON_CORE / 5 TOO_GENERAL / 1 MARK_AS_OVER_ANNOTATED / 1 NEW.
- GO:0004972 IBA enables ACCEPT as core (not downgraded to contributes_to): nmr-2 deletion abolishes NMDA-gated currents in AVA, as for other obligate pore subunits; heteromer with NMR-1 asserted as NEW complex row, which GOA lacked for nmr-2.
- GO:0007600 sensory perception (IEA/ARBA) MARK_AS_OVER_ANNOTATED: downstream interneuron receptor, not a sensory-perception protein.
- Parent channel/transport/receptor/membrane terms TOO_GENERAL; pathway/modulation/postsynaptic-potential framings KEEP_AS_NON_CORE. No IBA REMOVE/MARK, so no phylo run required.
- UniProt product name "PBPe domain-containing protein" understates established NR2-like NMDA subunit identity (WormBase description accurate); noted in reference review, no source defect filed for a name.
