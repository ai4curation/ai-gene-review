# Kaptin evidence records

Run the scripts from the repository root with the project Python environment. Each writes its table to standard output.

| Script | Data source and result |
| --- | --- |
| `intact.py` | IntAct positive records matching both the partner and the paper on the two imported KPTN interaction rows. The table preserves the detection and expansion methods. |
| `reactome.py` | Reactome Content Service paths through complexes and sets identify Q9Y664 at the lysosomal membrane in each of the four cited reactions. |
| `mappings.py` | Three InterPro2GO lines for IPR029982 and three UniProt location mappings name the terms transferred to human kaptin. |
| `family.py` | The PANTHER 19.0 alignment and full sequences map human Arg59 to column 56. Mouse Arg58 and chicken Arg51 occupy that column. Zebrafish Gln54 occupies it and precedes Lys55. All 33 aligned proteins are in SF2. |

The alignment measures residue identity and position. The comparison does not establish that a family member binds actin. The human platelet affinity study directly tested filament binding. [source: PMID:10099934 "2E4 binds to filamentous (F)-actin by F-actin affinity chromatography and is eluted from F-actin affinity columns and extracted from cells with ATP."]
