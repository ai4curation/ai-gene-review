# MARVELD2 database evidence

Run `python records.py` in an environment with Python and Requests. It writes the two tables in this directory. Each row includes its source URL. Database records can change between runs.

## Location and orthology

UniProt SL-0039 maps cell membrane to GO:0005886. Its SL-0265 record maps the label “Tight junction” to the specifically bicellular GO:0005923. InterPro2GO maps IPR008253 only to membrane. Ensembl Compara identifies human ENSP00000323264 and mouse ENSMUSP00000022137 as one-to-one orthologs. The Human Protein Atlas identifies cell junctions with gene-level Supported ICC/IF reliability. Its MCF-7 result used antibody HPA061726. The atlas images identify a junctional location without resolving the number of cells at a contact. [Source records](records.tsv)

## Annotation comparators

The two human angulin proteins LSR and ILDR1 each have two GO:1904274 tricellular tight junction assembly records. Occludin and tricellulin each have zero. For GO:0005198 structural molecule activity, CLDN1 and CLDN15 each have one electronic annotation. OCLN, MARVELD3 and MARVELD2 each have zero. Counting descendants gave the same counts for every comparator. The angulins provide positive examples from the same assembly process. The claudins provide positive examples of the structural term at a tight junction. The primary rescue, imaging and biochemical evidence in the gene review supplies the rationale for tricellulin. [Complete query parameters and results](comparators.tsv)
