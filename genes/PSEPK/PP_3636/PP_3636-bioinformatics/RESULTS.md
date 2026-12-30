# Evidence for the PP_3635–PP_3637 importer

## Chromosomal organization and direction of transport

In KT2440, the membrane subunit PP_3635, the exported binding protein PP_3636 and the ATPase PP_3637 occupy overlapping coding intervals on the same strand. The minus-strand coordinates are 4131200–4131955, 4131955–4133160 and 4133147–4133968, respectively. KEGG assigns the complementary NitT/TauT-family roles K02050, K02051 and K02049. The position of the receptor on the periplasmic side supports inward transport. Cotranscription, physical assembly and the ligand are inferences of differing strength. Gene order alone establishes none of them. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_3635+ppu:PP_3636+ppu:PP_3637)

## Sulfur-source evidence

The PP_3635 TreeGrafter donor PTN002409929 is a PTHR30151:SF25 leaf for PA2327 (Q9I1F1). In PANTHER v20 the leaf's biological-process slim includes cellular response to starvation. The exact sulfur-starvation term on PA2327 is an IBA from PTN000765473 with E. coli TauC (Q47539). TauC has a sulfur-starvation expression annotation citing PMID:8808933. The measured E. coli tau response supports the plausibility of the transfer. KT2440 also has a distinct tau locus, and the regulatory environment of PP_3635 has not been established by those donor observations. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30151) · [PA2327 GOA](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ9I1F1&goId=GO%3A0010438) · [TauC GOA](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ47539&goId=GO%3A0010438) · [van der Ploeg et al.](https://doi.org/10.1128/jb.178.18.5438-5446.1996)

In a native proteomic comparison of ethanesulfonate-grown and cysteine-grown KT2440, O’Connell reported increased abundance of the adjacent ATPase. Table S6 (printed p. 135) gives “PP_3637 1.132748 1.44108 Upregulated” (log2 fold change, log p-value, direction). This comparison changes the sulfur source. It neither measures PP_3635 induction during sulfur starvation nor tests ligand binding or translocation. [O’Connell, 2024, Table S6](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf#page=149)

## Domain and ligand evidence

The PP_3635 CATH FunFam 1.10.3720.10:FF:000003 and bacterial taxonomy satisfy one condition set of ARBA00034185 v0 for alkanesulfonate transmembrane transport. This explains the electronic substrate assignment. The adjacent receptor matches CDD cd13553 (NrtA/CmpA-like), while the KT2440 TauA and SsuA paralogs match cd13560 and cd13557, respectively. The primary structures of ligand-bound cyanobacterial CmpA and NrtA show how this receptor family can accommodate different solutes. E. coli TauABC and SsuABC also differ in substrate range in deletion/complementation studies. Neither comparison identifies the PP_3636 ligand. [ARBA rule](https://rest.uniprot.org/arba/ARBA00034185) · [CDD cd13553](https://www.ncbi.nlm.nih.gov/Structure/cdd/cd13553) · [Koropatkin et al.](https://doi.org/10.1074/jbc.M610222200) · [Eichhorn et al.](https://doi.org/10.1128/JB.182.10.2687-2695.2000)

UniRule UR000414660 v13 (PRU00441) maps PS50928 to ABC transporter complex and membrane. Its additional bacterial two-membrane branch assigns the keyword “Cell inner membrane”. PP_3635 carries PS50928 and the corresponding PRU00441 inner-membrane keyword. E. coli TauC has experimentally supported inner-membrane localization. [UniRule](https://rest.uniprot.org/unirule/UR000414660) · [E. coli TauC](https://www.uniprot.org/uniprotkb/Q47539/entry)

## Sequence comparisons

Run `python genes/PSEPK/PP_3636/PP_3636-bioinformatics/compare_importers.py` with Biopython from the repository environment. Each pair uses the full-length protein sequences, global alignment with BLOSUM62 and affine gap scores of −10 and −0.5. The denominator includes gap columns. The compared cyanobacterial receptors are Synechocystis PCC 6803 CmpA (Q55460) and NrtA (P73452).

| KT2440 subunit | Comparator | Identical residues / alignment columns |
| --- | --- | ---: |
| PP_3635 | KT2440 TauC (Q88RA2) | 84 / 281 |
| PP_3635 | KT2440 SsuC (Q88R94) | 79 / 272 |
| PP_3636 | KT2440 TauA (Q88RA0) | 94 / 443 |
| PP_3636 | KT2440 SsuA (Q88R96) | 80 / 424 |
| PP_3636 | Synechocystis CmpA (Q55460) | 109 / 521 |
| PP_3636 | Synechocystis NrtA (P73452) | 96 / 486 |

These are distant receptor matches across the full sequences, including export signals. They give little leverage for distinguishing ligands.

## Native fitness on nitrate

Borchert et al. published two single-nitrogen-source sodium nitrate experiments. The receptor has near-zero fitness scores under both conditions. These competitive-growth measurements provide no affirmative evidence for a nitrate transport assignment and cannot exclude redundancy. To reproduce the lookup, pass `--fitness-dir DIR` to the script, with `updated_sample_table.csv` and `rb_tn_Seq_332.csv` from the pinned dataset in DIR. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Published data, revision f68ee00](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Locus | set27IT016 | set27IT017 |
| --- | ---: | ---: |
| PP_3635 | 0.153 | 0.257 |
| PP_3636 | −0.034 | 0.036 |
| PP_3637 | −0.221 | −0.230 |
