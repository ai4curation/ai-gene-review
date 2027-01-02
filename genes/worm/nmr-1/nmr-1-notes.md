# nmr-1 (worm, UniProtKB:G5EGQ9) — Research & Curation Notes

## Core picture
- NMR-1 is the NMDA1-like pore subunit of the heteromeric NMR-1/NMR-2 NMDA receptor [source: PMID:18583134 "These data further support the notion that NMR-1 and NMR-2 form a heteromeric NMDAR."].
- Direct activity: [source: PMID:11545720 "Electrical recordings from the interneuron AVA show that NMDA-dependent currents are selectively disrupted in nmr-1 mutants."]; slow currents regulate reversal frequency/foraging and decode ASH glutamate release for osmotic (not mechanical) avoidance [PMID:12467596].
- Non-neuronal role at the oocyte cortex controlling UNC-43 CaMKII activation [PMID:16267094]; plasma-membrane ACCEPT rests on both sites.
- Memory retention requires NMR-1/NMR-2 in RIM [PMID:18583134]; recorded in description/notes, no separate NEW memory term manufactured.

## Key curation calls
- 29 rows (28 GOA + 1 NEW GO:0035249 glutamatergic synaptic transmission): 9 ACCEPT / 10 KEEP_AS_NON_CORE / 8 TOO_GENERAL / 1 MARK_AS_OVER_ANNOTATED / 1 NEW.
- GO:0004972 IBA contributes_to and ISS enables both ACCEPT as core; the ISS paper itself contains direct current recordings, so evidence is stronger than the code suggests.
- GO:0007600 sensory perception (IEA/ARBA) MARK_AS_OVER_ANNOTATED: ASH detects stimuli and releases glutamate; NMR-1 acts postsynaptically downstream.
- GO:0007268 chemical synaptic transmission IBA TOO_GENERAL beside NEW specific GO:0035249; parent channel/transport/receptor/membrane terms TOO_GENERAL likewise. No IBA REMOVE/MARK, so no phylo run required.
- GO:0007626 locomotory behavior IMP (PMID:16183052) KEEP_AS_NON_CORE: fax-1 mutants lose nmr-1/nmr-2 expression in AVA/AVE; indirect but curator full text not second-guessed.
- WormBase description accurate (forward movement, foraging, osmotic avoidance); UniProt record unreviewed, NMDA1-like domain IPR049872, locations ARBA electronic.
