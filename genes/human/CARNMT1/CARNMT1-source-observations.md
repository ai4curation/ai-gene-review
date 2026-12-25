# CARNMT1 source observations

Mapping records and structural observations checked 2026-12-25.

https://current.geneontology.org/ontology/external2go/interpro2go

    InterPro:IPR012901 Carnosine N-methyltransferase > GO:S-adenosylmethionine-dependent methyltransferase activity ; GO:0008757

https://current.geneontology.org/ontology/external2go/ec2go

    EC:2.1.1.22 > GO:carnosine N-methyltransferase activity ; GO:0030735

https://current.geneontology.org/ontology/external2go/rhea2go

    RHEA:14205 > GO:carnosine N-methyltransferase activity ; GO:0030735

https://current.geneontology.org/ontology/external2go/rhea2go

    RHEA:67076 > GO:protein-L-histidine N-pros-methyltransferase activity ; GO:0106370

https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go

    UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634

https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go

    UniProtKB-SubCell:SL-0091 Cytosol > GO:cytosol ; GO:0005829

https://rest.uniprot.org/arba/ARBA00088470.json

    ARBA00088470 {"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0030735","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}

Rule conditions from mainRule.conditionSets

    [{"conditions":[{"conditionValues":[{"value":"3.40.50.150:FF:000094"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Eukaryota","cvId":"2759"}],"type":"taxon","isNegative":false},{"conditionValues":[{"value":"Fungi","cvId":"4751"}],"type":"taxon","isNegative":true}]}]

https://rest.uniprot.org/arba/ARBA00091061.json

    ARBA00091061 {"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0035498","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}

Rule conditions from mainRule.conditionSets

    [{"conditions":[{"conditionValues":[{"value":"3.30.470.20:FF:000040"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"3.40.50.20:FF:000018"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Eukaryota","cvId":"2759"}],"type":"taxon","isNegative":false}]},{"conditions":[{"conditionValues":[{"value":"3.40.50.150:FF:000094"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Metazoa","cvId":"33208"}],"type":"taxon","isNegative":false}]}]

https://reactome.org/ContentService/data/query/R-HSA-8876789

Catalyst displayName

    carnosine N-methyltransferase activity of CARNMT1 [cytosol]

Cao et al., PMID:29463897. Experimental structure at https://www.ebi.ac.uk/pdbe/api/pdb/entry/summary/5yf2

    Crystal structure of CARNMT1 bound to anserine and SAH
    {"assembly_id":"1","name":"dimer","form":"homo","preferred":true}

PMID:29463897, Results and Figure 1d. SFG is the SAM analog sinefungin. Verified in the [published letter](https://pmc.ncbi.nlm.nih.gov/articles/PMC5938892/).

> CARNMT1 functions as a symmetric dimer

> Crystal structure revealed positioning of two copies of carnosine and SFG within one CARNMT1 dimer

## Family alignment

PANTHER 19.0, PTHR12303. Human Q8N4J0 positions 208, 210, 212, 316, 347 align to match columns 158, 160, 162, 267, 298 (1-based).
DROME|FlyBase=FBgn0023522|UniProtKB=Q9I7X6 PTHR12303:SF6 GGGDH
HUMAN|HGNC=23435|UniProtKB=Q8N4J0 PTHR12303:SF6 GGGDH
YEAST|SGD=S000004822|UniProtKB=Q03648 PTHR12303:SF11 GGGDG
YEAST|SGD=S000005036|UniProtKB=P53934 PTHR12303:SF6 GGGDH
PTHR12303:SF11 (3 leaves): G208/G210/G212 in 3; D316 in 3; H347 in 0; all five in 0.
PTHR12303:SF13 (3 leaves): G208/G210/G212 in 2; D316 in 3; H347 in 0; all five in 0.
PTHR12303:SF6 (115 leaves): G208/G210/G212 in 107; D316 in 113; H347 in 111; all five in 104.

Counts use all family match rows in the PANTHER 19.0 release. Resolve the human leaf by accession, map native positions with FamilyAlignment.embedding and column_of_position, and tally the aligned characters by release subfamily. A gap does not count as a match.
