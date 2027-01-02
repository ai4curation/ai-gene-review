# HVO_2419 (D4GWR6) compared with archaeal, bacterial and eukaryotic HMG-CoA synthases

## Method

`compare_hmgcs.py` fetches UniProt sequences and makes global pairwise alignments
(Biopython PairwiseAligner, BLOSUM62, gap open -10, gap extend -0.5, free end gaps). For
each comparator it reports identity over aligned columns, the fraction of the 445-residue
H. volcanii protein that aligns, the H. volcanii segments of 15 or more residues left
unaligned, and the comparator residues aligned with the three UniProt active-site residues
of the query. Run with `python compare_hmgcs.py` (run on 2026-12-19; its output is reproduced
verbatim below).

## Output

# Query D4GWR6 H. volcanii HmgB (HVO_2419), recombinant enzyme characterised (PMID:23794621): 445 aa

| Comparator | Length | Identity (aligned cols) | Query coverage | Query segments unaligned (>=15 aa) | Residues at query 83/120/244 |
|---|---|---|---|---|---|
| Q9HPJ0 H. salinarum VNG_1615G (haloarchaeal ortholog; PANTHER tree leaf) | 445 | 74.2% (445) | 100.0% | none | E83/C120/H244 |
| A0A384E143 M. thermolithotrophicus HMGCS (isolated in thiolase-DUF35-HMGCS complex, PMID:29531083) | 349 | 32.4% (340) | 76.4% | 260-303, 431-445 | E82/C114/H238 |
| Q58941 M. jannaschii MJ1546 | 345 | 29.7% (327) | 73.5% | 262-305, 401-445 | E80/C112/H234 |
| Q9UWU0 S. solfataricus SSO0535 | 350 | 29.4% (330) | 74.2% | 260-289, 299-321, 421-445 | E80/C112/H237 |
| Q9FD71 E. faecalis MvaS (bacterial) | 383 | 30.6% (379) | 85.2% | 276-290, 299-316 | E79/C111/H233 |
| Q01581 Human HMGCS1 | 520 | 34.0% (418) | 93.9% | none | E95/C129/H264 |
| P54839 S. cerevisiae ERG13 | 491 | 28.7% (422) | 94.8% | none | E127/C159/H296 |

Query residues at the UniProt active sites: E83 (ACT_SITE proton donor/acceptor), C120 (ACT_SITE acyl-thioester intermediate), H244 (ACT_SITE proton donor/acceptor)

## Interpretation

- The catalytic triad of HMG-CoA synthases (Glu, the acylated Cys and His) is present in
  HVO_2419 (Glu83, Cys120, His244) and aligns with the triad of every comparator.
- HVO_2419 is a long-form HMG-CoA synthase. Like its H. salinarum ortholog (74% identity
  over the full length), it is about 100 residues longer than the 345-350-residue
  HMG-CoA synthases of M. jannaschii, S. solfataricus and M. thermolithotrophicus. Against
  those three short archaeal enzymes, about a quarter of HVO_2419 is left unaligned: an
  internal segment near residues 260-305 and the C-terminus. Against human HMGCS1 and yeast
  ERG13, 94-95% of HVO_2419 aligns, with no unaligned segment of 15 residues or more.
- Identity is similar (29-34%) to every non-haloarchaeal comparator, archaeal, bacterial or
  eukaryotic, so pairwise identity does not place the haloarchaeal enzyme closer to the
  short archaeal type that M. thermolithotrophicus isolates as a thiolase-DUF35-HMG-CoA
  synthase complex (PMID:29531083).
- Limits: pairwise alignments only, no phylogeny. The analysis says nothing direct about
  complex formation; it shows only that the H. volcanii enzyme differs in length and in two
  regions from the short archaeal synthases whose complex has been characterised.

## Gene neighbourhood: is the HMG-CoA synthase gene clustered with a thiolase and a DUF35 scaffold?

`gene_neighbourhood.py` asks, for H. volcanii and two comparator archaea, whether the
EC 2.3.3.10 gene sits beside an acetoacetyl-CoA thiolase (Pfam PF00108) and a DUF35/ChsH2
OB-fold protein (PF01796), the two partners of the archaeal thiolase-DUF35-HMG-CoA synthase
complex (PMID:29531083). It lists the entries whose ordered locus number is within four of the
synthase and, separately, every PF01796 and PF00108 protein in each proteome. Run with
`python gene_neighbourhood.py` (run on 2026-12-19; its output is reproduced verbatim below).

### Output

## Haloferax volcanii DS2 (taxon 309800, locus prefix HVO)

HMG-CoA synthase: D4GWR6 (HVO_2419, hmgB; locus 2419) Hydroxymethylglutaryl-CoA synthase [PF01154, PF08540]
  Entries with locus number within +/-4 of 2419:
    D4GWR2 (HVO_2415; locus 2415) DUF88 family protein [PF01936]
    D4GWR3 (HVO_2416, tatD; locus 2416) 3'-5' ssDNA/RNA exonuclease TatD [PF01026]
    D4GWR4 (HVO_2417; locus 2417) DUF2150 family protein [PF09920]
    D4GWR5 (HVO_2418; locus 2418) Secreted glycoprotein [PF02369, PF22352]
    D4GWR6 (HVO_2419, hmgB; locus 2419) Hydroxymethylglutaryl-CoA synthase [PF01154, PF08540]
    D4GSH0 (HVO_2421; locus 2421) Cro/C1 family transcription regulator [PF13560]
    D4GSK0 (HVO_2422; locus 2422) YdjM family protein [PF04307]
    D4GSM6 (HVO_2423; locus 2423) GNAT family acetyltransferase [PF00583]

  PF01796 (DUF35 / ChsH2 OB-fold) proteins in this proteome:
    D4GUH3 (HVO_0834; locus 834) DUF35 family protein [PF01796]
    D4GVK1 (HVO_1024; locus 1024) Acetyl-CoA C-acetyltransferase small subunit [PF01796]
  PF00108 (thiolase N-terminal) proteins in this proteome:
    D4GRI4 (HVO_A0522, acaB4; locus None) Acetyl-CoA C-acyltransferase [PF00108, PF22691]
    D4GUH4 (HVO_0835, acaB1; locus 835) Acetyl-CoA C-acetyltransferase [PF00108, PF22691]
    D4GVK2 (HVO_1025, acaB2; locus 1025) Acetyl-CoA C-acetyltransferase catalytic subunit [PF00108, PF22691]
    D4GTE3 (HVO_1914, acaB3; locus 1914) acetyl-CoA C-acyltransferase [PF00108, PF02803]

## Saccharolobus solfataricus P2 (taxon 273057, locus prefix SSO)

HMG-CoA synthase: Q9UWU0 (SSO0535; locus 535) Hydroxymethylglutaryl-CoA synthase [PF08541]
  Entries with locus number within +/-4 of 535:
    O08424 (SSO0531, hmgA; locus 531) 3-hydroxy-3-methylglutaryl-coenzyme A reductase [PF00368]
    Q7LXW3 (SSO0532; locus 532) DNA-binding protein [PF01796, PF12172]
    Q7LXW2 (SSO0534, acaB-1; locus 534) Acetyl-CoA c-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-1) [PF00108, PF22691]
    Q9UWU0 (SSO0535; locus 535) Hydroxymethylglutaryl-CoA synthase [PF08541]
    Q9UWU1 (SSO0536; locus 536) Arginine decarboxylase proenzyme [PF02675]
    Q7LXW1 (SSO0537; locus 537) Uncharacterized protein [no Pfam]
    Q7LXW0 (SSO0538; locus 538) Uncharacterized protein [no Pfam]
    Q7LXV9 (SSO0539; locus 539) Uncharacterized protein [no Pfam]

  PF01796 (DUF35 / ChsH2 OB-fold) proteins in this proteome:
    Q7LXW3 (SSO0532; locus 532) DNA-binding protein [PF01796, PF12172]
    Q97WQ4 (SSO2064; locus 2064) DNA-binding protein [PF01796, PF12172]
    Q97VJ8 (SSO2626; locus 2626) DNA-binding protein [PF01796, PF12172]
    Q97UW9 (SSO2872; locus 2872) 3-hydroxybutyryl-CoA epimerase [PF01796, PF12172]
  PF00108 (thiolase N-terminal) proteins in this proteome:
    Q7LXW2 (SSO0534, acaB-1; locus 534) Acetyl-CoA c-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-1) [PF00108, PF22691]
    Q97WQ6 (SSO2062, acaB-3; locus 2062) Acetyl-CoA C-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-3) [PF00108, PF22691]
    Q97W61 (SSO2377, acaB-4; locus 2377) Acetyl-CoA c-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-4) [PF00108, PF02803]
    Q97VV9 (SSO2496, acaB-5; locus 2496) Acetyl-CoA c-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-5) [PF00108, PF02803]
    Q97VJ9 (SSO2625, acaB-7; locus 2625) Acetyl-CoA c-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-7) [PF00108, PF22691]
    Q97VD4 (SSO2697, acaB-8; locus 2697) Acetyl-CoA c-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-8) [PF00108, PF22691]
    Q97UW8 (SSO2874, acaB-9; locus 2874) Acetyl-CoA c-acetyltransferase (Acetoacetyl-CoA thiolase) (AcaB-9) [PF00108, PF22691]

## Methanocaldococcus jannaschii (taxon 243232, locus prefix MJ)

HMG-CoA synthase: Q58941 (MJ1546; locus 1546) Hydroxymethylglutaryl-CoA synthase [PF08541]
  Entries with locus number within +/-4 of 1546:
    Q58937 (MJ1542; locus 1542) Uncharacterized protein MJ1542 [PF13304]
    Q58938 (MJ1543, ilvC; locus 1543) Ketol-acid reductoisomerase (NADP(+)) [PF01450, PF07991]
    Q58939 (MJ1544; locus 1544) Uncharacterized protein MJ1544 [PF13173, PF13635, PF30184]
    Q58940 (MJ1545; locus 1545) Uncharacterized HTH-type transcriptional regulator MJ1545 [PF01381]
    Q58941 (MJ1546; locus 1546) Hydroxymethylglutaryl-CoA synthase [PF08541]
    Q58942 (MJ1547; locus 1547) Putative protein adenylyltransferase MJ1547 [PF18765]
    Q58943 (MJ1548; locus 1548) Putative RNase MJ1548 [PF01934]
    Q58944 (MJ1549; locus 1549) Acetyl-CoA acetyltransferase [PF00108, PF22691]
    Q58945 (MJ1550; locus 1550) Uncharacterized protein MJ1550 [no Pfam]

  PF01796 (DUF35 / ChsH2 OB-fold) proteins in this proteome:
    Q58947 (MJ1552; locus 1552) DUF35 domain-containing scaffold protein [PF01796, PF12172]
  PF00108 (thiolase N-terminal) proteins in this proteome:
    Q58944 (MJ1549; locus 1549) Acetyl-CoA acetyltransferase [PF00108, PF22691]


### Interpretation

- In M. jannaschii the synthase MJ1546, the proteome's only thiolase-fold acetyl-CoA
  acetyltransferase (MJ1549) and its only DUF35 protein (MJ1552, which UniProt names a
  "DUF35 domain-containing scaffold protein") lie within seven locus numbers of each other.
  In S. solfataricus the four upper-pathway genes are adjacent: HMG-CoA reductase SSO0531,
  the DUF35 protein SSO0532, the acetoacetyl-CoA thiolase SSO0534 and the synthase SSO0535.
- In H. volcanii the synthase HVO_2419 has no thiolase, DUF35 protein or other mevalonate-pathway
  gene within four locus numbers; the HMG-CoA reductase (HVO_2583) is likewise isolated. The two
  PF01796 proteins of the proteome each sit beside a thiolase elsewhere (HVO_0834 beside acaB1
  HVO_0835, HVO_1024 beside acaB2 HVO_1025) and are annotated as the small and catalytic subunits
  of an acetyl-CoA C-acetyltransferase, the haloarchaeal beta-ketothiolase arrangement associated
  with polyhydroxyalkanoate metabolism rather than with the mevalonate pathway.
- Limits: locus adjacency is a proxy for genomic adjacency and says nothing about whether the
  proteins associate; the H. volcanii enzyme has only been studied as an isolated recombinant
  protein, which is catalytically competent on its own (PMID:23794621), and no pull-down or
  native isolation has been reported for it. The absence of co-location is a reason to test
  complex formation in haloarchaea, not evidence that the complex is absent.
