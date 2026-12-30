# Entpd1 (mouse) review notes

- **Platelet rows are sign-inverted and were modified, not kept.** `GO:0070527` platelet aggregation
  (IEA, ISO, ISS) goes to `GO:0090331` negative regulation of platelet aggregation and `GO:0030168`
  platelet activation (IDA) to `GO:0010544` negative regulation of platelet activation. CD39
  hydrolyses platelet-activating ADP to AMP and terminates aggregation; in the same paper it is
  NTPDase2, which stops at ADP, that activates platelets. A sign correction is the long-standing
  lateral use of MODIFY, so it is applied to propagated rows too (as mouse Hmox1 does on main).

- **Every individual nucleotide activity accepted.** The mouse record carries the curated reaction for
  ATP, ADP, GTP, GDP, CTP, CDP, UTP, UDP, ITP and IDP, so the CDP and UDP phosphatase rows that the
  human review leaves undecided are accepted here on the strength of that reaction list.

- **`GO:0005604` basement membrane (IDA) marked as over-annotation**, not removed: the cited abstract
  places NTPDase1 on endothelium and endocardium and NTPDase2 in the adventitia, and a two-pass
  membrane protein is not a matrix component — but only the abstract is cached.

- **`GO:2001170` negative regulation of ATP biosynthetic process marked as over-annotation**: the
  enzyme destroys extracellular ATP; it does not regulate intracellular ATP synthesis.

- Undecided: `GO:0008021` synaptic vesicle, `GO:0043025` neuronal cell body, `GO:0033602` negative
  regulation of dopamine secretion — rat transfers with no readable donor evidence.
