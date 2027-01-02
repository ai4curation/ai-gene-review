# daf-5 notes

Sign check: DAF-5 represses transcription (negative, with DAF-3) and positively regulates dauer development; it is a Smad co-factor in the worm, not a Smad antagonist as mammalian Sno/Ski proteins are. DNA-binding IBA rows are removed on domain evidence.

## Judgement calls

- GO:0000978 RNA polymerase II cis-regulatory region sequence-specific DNA binding (IBA): REMOVE — DAF-5 is a Ski-family corepressor, not a Smad; its SAND-like domain (IPR010919) has no demonstrated sequence-specific DNA binding and it is recruited by DAF-3. The IBA seeds are paralogs only (phylo: 0 orthologs, 1 paralog seed at the family root).
- GO:0000981 DNA-binding transcription factor activity, RNA polymerase II-specific (IBA): MODIFY — DAF-5 is not a DNA-binding transcription factor despite its SAND-like domain; it is a transcription corepressor recruited by DAF-3. Replaced with transcription corepressor activity.
- GO:0005515 protein binding (IPI): REMOVE — Generic protein binding is uninformative; the partner is DAF-3, captured by the SMAD binding rows.
- GO:0005737 cytoplasm (IBA and IDA): KEEP_AS_NON_CORE — Sub-compartment unresolved from the accessible record: PMID:14681186 is abstract-only in the cache with no localization text and UniProt records only Nucleus for it, so no NEW cytosol row is proposed (unlike daf-3, where the cached paper quotes a predominantly cytoplasmic fusion).
- GO:0030514 negative regulation of BMP signaling pathway (IBA): MODIFY — Branch correction to negative regulation of transforming growth factor beta receptor signaling pathway, supported by DAF-3/DAF-5 feedback repression of daf-7/daf-8 transcription (PMID:20081192). Judgement call, since DAF-5 is also a downstream effector antagonized by the pathway.
- GO:0008340 determination of adult lifespan (IMP): MARK_AS_OVER_ANNOTATED — Indirect organismal output through insulin signaling, not lifespan determination by DAF-5 itself.
