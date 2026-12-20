# Human ANKH and extracellular mineralization

Human ANKH (Q9HCJ1) is the only reviewed human member of PTHR28384. A reviewed UniProtKB query for xref:panther-PTHR28384 returned six proteins, all SF1, including mouse Ankh (Q9JHZ2). The InterPro member endpoint returned no inventory, so the family member table uses those Swiss-Prot records. The PANTHER 19.0 alignment places mouse and human together across 489 aligned residues. Both the human sequence and the older mouse literature use ANK for the protein. Falcon research was unavailable. The primary studies below were examined manually.

## Substrate and topology

Szeri and colleagues measured ATP and citrate release by ANKH-expressing cells. Citrate in urine also fell below detection in a patient lacking functional ANKH. Removing ENPP1 separated continued ATP release from loss of extracellular pyrophosphate accumulation. ATP release thus explains how ANKH supplies pyrophosphate for control of mineral deposition. The experiments establish cellular flux. A reconstituted transport mechanism and the contribution of associated proteins remain open. The [cellular and in vivo substrate study](https://pubmed.ncbi.nlm.nih.gov/32639996/) and [ENPP1 separation experiment](https://pubmed.ncbi.nlm.nih.gov/35147247/) underpin the proposed module with ENPP1.

The older [human CMD study](https://pubmed.ncbi.nlm.nih.gov/11326272/) proposed PPi passage from mutation mapping and a helix model. Its “outer cell membrane” denotes the plasma membrane. A later [human fibroblast study](https://pubmed.ncbi.nlm.nih.gov/20943778/) detected the L244S protein there despite impaired function. The [oocyte study](https://pubmed.ncbi.nlm.nih.gov/17186460/) detected saturable uptake of radiolabeled PPi with mouse ANK. Uptake in this heterologous assay and extracellular ATP hydrolysis in human cells are compatible. Neither result establishes transport of orthophosphate. The GO definition and the status of the suggested diphosphate alternative are recorded below. Reactome R-HSA-5226964 lists diphosphate(3-) and human ANKH and retains the early model of direct PPi efflux.

## Orthology and biological process

The QuickGO donor record for Q9JHZ2 traces the Ensembl terms to MGI experiments. In [mouse osteoblasts](https://pubmed.ncbi.nlm.nih.gov/12817751/), Ank loss altered extracellular PPi, osteopontin and matrix mineralization. [Mutant aortas](https://pubmed.ncbi.nlm.nih.gov/21490328/) calcified more in culture. [Smooth muscle](https://pubmed.ncbi.nlm.nih.gov/15625282/) and [cementoblast](https://pubmed.ncbi.nlm.nih.gov/31059863/) experiments link PPi availability to differentiation. These findings distinguish regulation of mineral deposition from direct roles in gene expression, maintenance of free calcium, and activity in the extracellular region. The abstract of the osteoblast study leaves the specific sodium-phosphate challenge unresolved.

## Row inventory and citrate transport

Human GOA contains 36 rows. The two located_in plasma membrane ISS rows have identical reference and donor but different dates (2010-06-04 and 2011-03-23). Both are retained. Exact-term QuickGO queries for citrate transport (GO:0015746) found zero rows for human Q9HCJ1, mouse Q9JHZ2 or rat P58366 and 14,186 globally. Its parent is tricarboxylic acid transport (GO:0006842). Neither ATP export nor the generic transmembrane transport row specifies movement of citrate. The production GO-CAM index has no activity for Q9HCJ1. The new citrate process rests on measured cellular efflux; its molecular mechanism remains open.

## InterPro source receipt

The [IPR009887 record](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR009887/) describes the membrane and the older substrate model in the same sentence: “The ANK protein spans the outer cell membrane and shuttles inorganic pyrophosphate (PPi), a major inhibitor of physiologic and pathologic calcification, bone mineralisation and bone resorption”. Its GO mappings include GO:0016020, GO:0005315 and GO:0035435. The cell-surface location agrees with fibroblast imaging; neither the PPi wording nor the human assays establish orthophosphate translocation.

## GO substrate and ancestry check, 2026-12-20

[QuickGO GO:0005315](https://www.ebi.ac.uk/QuickGO/term/GO:0005315) defines the activity as “Enables the transfer of phosphate ions from one side of a membrane to the other, up its concentration gradient. The transporter binds the solute and undergoes a series of conformational changes. Transport works equally well in either direction and is driven by a chemiosmotic source of energy. Secondary active transporters include symporters and antiporters.” Its is_a ancestors include GO:0015291 (secondary active transmembrane transporter activity). The oocyte assay measured entry of radiolabeled PPi. The ENPP1 knockout tested appearance of extracellular PPi during ATP efflux. Neither assay measured chemiosmotically driven uphill movement of phosphate ions.

QuickGO lists GO:0030504 as obsolete and returns no live is_a or part_of ancestors. The obsoletion comment reads “The reason for obsoletion is that this term was an unnecessary and confusing grouping term.” Accordingly GO:0030504 is not a current descendant or replacement for GO:0005315. [QuickGO GO:0030504](https://www.ebi.ac.uk/QuickGO/term/GO:0030504)

Exact-term QuickGO queries for citrate transmembrane transporter activity (GO:0015137) returned zero for Q9HCJ1, Q9JHZ2 and P58366 and 14,174 globally. GO:0015137 specializes carboxylic acid transmembrane transporter activity and is part of citrate transport. The cellular efflux assay and reviewed Rhea reaction support the citrate MF on the same basis as the ATP MF. The process annotation records net citrate movement by cells. Purified-protein translocation remains untested for both substrates. [QuickGO GO:0015137](https://www.ebi.ac.uk/QuickGO/term/GO:0015137)

[QuickGO GO:0035435](https://www.ebi.ac.uk/QuickGO/term/GO:0035435) defines the phosphate process as “The process in which a phosphate is transported across a membrane.”
