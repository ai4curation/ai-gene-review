# daf-5 notes

Sign check: DAF-5 represses transcription (negative, with DAF-3) and positively regulates dauer development; it is a Smad co-factor in the worm, not a Smad antagonist as mammalian Sno/Ski proteins are. DNA-binding IBA rows are removed on domain evidence.

## Judgement calls

- GO:0000978 RNA polymerase II cis-regulatory region sequence-specific DNA binding (IBA): REMOVE — DAF-5 is a Ski-family corepressor with a c-Ski SMAD-binding domain and no MH1 or other demonstrated DNA-binding domain; it is recruited by DAF-3. The IBA seeds are paralogs only (phylo: 0 orthologs, 1 paralog seed at the family root).
- GO:0000981 DNA-binding transcription factor activity, RNA polymerase II-specific (IBA): MODIFY — DAF-5 is not a DNA-binding transcription factor; it is a transcription corepressor recruited by DAF-3. Replaced with transcription corepressor activity.
- GO:0005515 protein binding (IPI): REMOVE — Generic protein binding is uninformative; the partner is DAF-3, captured by the SMAD binding rows.
- GO:0005737 cytoplasm (IDA): MODIFY — Diffuse cytoplasmic pool; cytosol is the precise term, as for DAF-3.
- GO:0030514 negative regulation of BMP signaling pathway (IBA): MODIFY — Branch correction: DAF-5 acts in the DAF-7 dauer branch, not DBL-1 BMP signaling. Its Ski-family sign as a negative regulator of TGF-beta signalling output is retained as negative regulation of transforming growth factor beta receptor signaling pathway; genetically daf-5 loss suppresses dauer-constitutive signalling mutants. This is a judgement call, since DAF-5 is also a downstream effector of the pathway.
