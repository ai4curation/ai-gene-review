# sox2 (zebrafish, UniProtKB:Q6P0E1) review notes

Module: zebrafish inner ear and lateral line sensory organ development.

## Source files

- `sox2-uniprot.txt`: Swiss-Prot entry SOX2_DANRE (Q6P0E1, entry version 138), fetched as text from the
  EBI Proteins API (`https://www.ebi.ac.uk/proteins/api/proteins/Q6P0E1`) because rest.uniprot.org is blocked here.
- `sox2-goa.tsv`: GOA rows from QuickGO through the repo's `fetch_goa_data` (44 rows: 9 IBA, 5 IEA,
  plus ZFIN IDA/IPI/IMP/IGI/IC rows).
- The stub review was seeded from every GOA row; I did not re-run fetch-gene.
- Publications cached afterwards with `ai-gene-review fetch-pmid`: PMID:20463883, PMID:21801718,
  PMID:28577895, PMID:36795618, PMID:17443814, PMID:16543359 (the last two were cited by UniProt but not cached).
- Literature search: Europe PMC REST, `TITLE:"sox2" AND TITLE:"zebrafish"` (15 hits) and a sox2 + zebrafish +
  hair cell / lateral line / neuromast / Muller glia search (96 hits), plus `TITLE:"B1 SOX" AND zebrafish`.

## Identity and paralogs

Zebrafish has six B1 sox genes: sox1a, sox1b, sox2, sox3, sox19a and sox19b [source: PMID:16408288 "We have identified six zebrafish B1 sox genes, which include pan-vertebrate sox1a/b, sox2, and sox3, and also fish-specific sox19a/b."].
Several papers assay sox2 and sox3 side by side (Gou et al. 2018a,b); I quoted only sox2 results. The B1 SOX ChIP in
PMID:20463883 used an anti-SOX2 antibody that cross-reacts weakly with other B1 SOX proteins, so the signal is not
specific to sox2 [source: PMID:20463883 "ChIP analysis using anti-SOX2 antibody that weakly cross-reacts with SOX3/19A/19B revealed specific binding of B1 SOX to these regulatory sequences in the zebrafish embryo"].

## Molecular function

- HMG box at residues 38-106 (PROSITE rule); UniProt FUNCTION: transcriptional activator, citing PMID:16408288.
- B1 SOX proteins of zebrafish share transactivation potential [source: PMID:16408288 "SOX19A/B proteins show a transcriptional activation potential that is similar to other B1 SOX proteins."]. Abstract only.
- Redundancy in the early embryo [source: PMID:20463883 "Only the quadruple knockdown of the four B1 sox genes sox2/3/19a/19b resulted in very severe developmental abnormalities, confirming that the B1 sox genes are functionally redundant."].
- Sox2 ChIP-seq peaks coincide with Pou5f1 peaks at mych [source: PMID:24643012 "Three Pou5f1 ChIP-Seq peaks also correlated with Sox2 ChIP-Seq peaks, suggesting that Pou5f1 and Sox2 act together in this regulation."].
- PMID:23950494 (Leichsenring 2013, Science) is abstract-only here; the abstract is about Pou5f1 at SOX-POU sites. The
  ZFIN IDA and IPI sequence-specific DNA binding rows are deferred to the curator. I could not resolve the ZFIN gene ids
  in the IPI WITH column because zfin.org is blocked; one of them, ZDB-GENE-030909-1, is sox2 itself.

## Inner ear and lateral line

- Otic expression starts at about 14 hpf, after atoh1b, in the future maculae [source: PMID:20025865 "Expression of sox2 begins after the onset of sensory epithelium development and is regulated by Atoh1a/b, Fgf and Notch."].
- Knockdown slows hair cell accumulation through sporadic hair cell death [source: PMID:20025865 "Knockdown of sox2 does not prevent hair cell production, but the rate of accumulation is reduced due to sporadic death of differentiated hair cells."].
- No hair cell regeneration after laser ablation in morphants [source: PMID:20025865 "In contrast, regeneration does not occur in sox2-depleted embryos."]; regeneration is by support-cell transdifferentiation.
- Misexpression [source: PMID:20025865 "Activation of hs:sox2 at 18hpf caused a 20–30% increase in the number of hair cells produced by 40 hpf"]; sox2 does not block atoh1a [source: PMID:20025865 "Co-activation of hs:atoh1a and hs:sox2 also led to formation of ectopic hair cells"].
- Competence factor [source: PMID:21801718 "We conclude that Sox2 and Fgf3/8 act as competence factors that facilitate Atoh1a’s ability to promote sensory development."].
- Null mutant (sox2 x50, TALEN) [source: PMID:29355523 "sox2−/− mutants show a 25% reduction in the number of hair cells at 38.5 hpf"]; [source: PMID:29355523 "Our mutant analysis in zebrafish showed that sox2 is uniquely required for sensory development while sox3 is uniquely required for neurogenesis."].
- Placode induction, minor role [source: PMID:29355522 "In sox2−/− mutants, otic expression of pax8 is normal whereas the domain of pax2a at 12 hpf is reduced by about 15%"]; [source: PMID:29355522 "This shows that sox2 is also required for normal otic induction, although sox2−/− mutants recover to form a morphologically normal otic vesicle by 26 hpf"].
- Lateral line: expression only in the peer-reviewed literature I found [source: PMID:17443814 "The zebrafish sox2 gene is strongly expressed in neuromast progenitor cells"]. Europe PMC also lists 2019 and 2025 preprints on Sox2/Sox3 in lateral line development and regeneration with no PMID; I did not use them.

## Other tissues

- Epithalamus [source: PMID:24498133 "Sox2 negatively regulates pineal neurogenesis."] (morpholino only).
- Motor neurons [source: PMID:32292330 "The deficiency of Sox2 in zebrafish larvae resulted in abnormal PMN development, including truncated but excessively branched CaP axons, loss of MiP, and increase of undifferentiated neuron cells."]; independent mutant [source: PMID:36795618 "The deficiency of sox2 in zebrafish resulted in abnormal motoneuron axons in the regions of trunk, tail, and swim bladder."].
- Retina amacrine cells [source: PMID:38363811 "disruption of sox2 resulted in a significant decrease in the number of sox2+ type"]. The optokinetic test in this paper used cell ablation [source: PMID:38363811 "We ablated bhlhe22+ and sox2+ type by bhlhe22/bhlhe23 double disruption and the nitroreductase/metronidazole system, respectively"], with TgBAC(sox2:gal4ff,uas:nfsB-mCherry) fish. So the ZFIN row "detection of light stimulus involved in visual perception" does not test Sox2 function. I could not open the genotype ZDB-GENO-260521-2 (zfin.org blocked), so this is marked over-annotated, not removed.
- Muller glia [source: PMID:28577895 "Morpholino-mediated knockdown of Sox2 expression resulted in decreased numbers of proliferating Müller glia"]; [source: PMID:28577895 "Thus, Sox2 is necessary and sufficient for Müller glia proliferation."]. No GOA row; added as NEW glial cell proliferation.
- Spinal cord injury [source: PMID:25150399 "Sox2 knockdown significantly decreased the number of proliferating cells at 5dpl."] (abstract only).
- Fin regeneration [source: PMID:20089153 "This demonstrates that both pou5f1 and sox2 are not only present in the fin blastema but also necessary for regeneration at 3 dpa"].
- Eye morphogenesis (PMID:16603149): abstract only and the abstract does not mention a sox2 phenotype. The sox2
  morpholino used by Millimaki 2010 and Christen 2010 was first described here, so sox2 was assayed; left UNDECIDED.

## Term checks (QuickGO, 2026-12-13)

All authored ids resolved and are not obsolete: GO:0001228, GO:0000978, GO:0005634, GO:0045944, GO:0060119,
GO:0070659 (inner ear sensory epithelium regeneration), GO:0071599, GO:0035881 (amacrine cell differentiation),
GO:0014009 (glial cell proliferation). Comparator checks for the NEW rows: GO:0035881 is carried by IMP/IDA by
zebrafish ptf1a and mouse Foxn4, Ptf1a and Neurod1; GO:0014009 by IMP by mouse Nfia, Nfib, Nfix, Sox4 and Sox11.

## Not checked

- PANTHER trees for the 9 IBA rows (`just phylo` cannot run here). The forebrain and inner ear development IBA nodes
  list only zebrafish sox2 itself as the experimental descendant.
- ZFIN genotype and morpholino records (zfin.org blocked).
- Full text of PMID:16408288, PMID:16603149, PMID:23950494, PMID:25150399, PMID:16543359 and PMID:17443814.

## Second review (2026-12-13)

Changes after an independent reviewer's findings:
- GO:0043565 sequence-specific DNA binding (IDA/IPI, PMID:23950494), still ACCEPT: deleted the sentence calling
  the IBA cis-regulatory term "the more specific statement" (it argued too-general while accepting). Replaced the
  Pou5f1-only quote with one naming SOX-POU sites ("occupies SOX-POU binding sites before the onset of zygotic
  transcription") and added a FIND_SUPPORT full_text_request, since the abstract never names Sox2.
- Description "zygotically from about 30% epiboly": not in the cached PMID:16408288 abstract, but verified in
  the cached full text of PMID:20463883 (Okuda et al. 2010, citing Okuda 2006) [source: PMID:20463883 "sox3 and sox19a are activated around the 1000-cell stage, and sox2 around the 30% epiboly (30%E) stage"]. Kept.
