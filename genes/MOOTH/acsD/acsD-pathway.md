# AcsD in Wood–Ljungdahl carbon fixation

The corrinoid iron-sulfur protein (CFeSP) carries methyl groups during acetyl-CoA synthesis in Moorella thermoacetica. AcsD is its small subunit. [source: PMID:8449924 "The corrinoid/iron-sulfur protein (C/Fe-SP) from Clostridium thermoaceticum acts as a methyl group carrier in the anaerobic acetyl-CoA pathway of CO and CO2 fixation."] [source: PMID:22419154 "Two CFeSPs are present in the complex, each containing two subunits."]

The AcsC large subunit holds the mobile cobamide-binding domain and the iron-sulfur domain. The AcsD cap contacts the corrin ring in its resting position. The assembled carrier can use the native cobamide or vitamin B12. [source: PMID:22419154 "The small subunit (35 kDa) is a TIM barrel which acts as the B12 ... cap ... in the ChCFeSP structure9, while the large subunit (48 kDa) has three domains joined by linkers: an N-terminal Fe4S4 activation domain (residues 1–57), a TIM barrel domain (residues 93–312), and a C-terminal B12-binding domain (residues 325–446)."] [source: PMID:22419154 "In transitioning between ... resting ... and ... en route ... positions, the B12 corrin ring breaks three interactions with the ... capping ... domain and forms new contacts, including an H bond with Asn203 of MeTr (Fig. 2a-b)."] [source: PMID:8449924 "The C/Fe-SP was found to utilize with equal efficiency either vitamin B12 or the natural cofactor 5-methoxybenzimidazolylcobamide as a methyl carrier."]

The AcsE methyltransferase docks against AcsD. A methyl group passes from methyltetrahydrofolate to the carrier, then from methylated CFeSP to the A-cluster of acetyl-CoA synthase. [source: PMID:22419154 "Contacts between this helix and its preceding loop with a CFeSP small subunit helix (residues 191–204) form the primary interactions between MeTr and CFeSP (Supplementary Fig. 3)."] [source: PMID:22419154 "Collectively, these data demonstrate enzymatic transfer of the CH3-H4folate methyl group to CFeSP-bound B12, evidence that the B12-domain is able to move at least ~18 Å to trigger methyltransfer within the crystal."] [source: PMID:22419154 "CFeSP then delivers the methyl group to the Ni2Fe4S4 active site metallocluster (A-cluster) of acetyl-CoA synthase (ACS), where it becomes the methyl of acetyl CoA, and B12 returns to its nucleophilic Co(I) state."]

```mermaid
graph TD
    A["CO2 + H2O"] --> B["Formate"]
    B --> C["10-Formyl-H4folate"]
    C --> D["5,10-Methenyl-H4folate"]
    D --> E["5,10-Methylene-H4folate"]
    E --> F["5-Methyl-H4folate"]
    F --> G["CFeSP carrier (AcsC and AcsD)"]
    H["5'-Methoxybenzimidazolyl Cobamide Cofactor"] -.-> G
    I["AcsE: Methyltransferase"] --> G
    G --> J["Methylated CFeSP"]
    J --> K["AcsB: Acetyl-CoA Synthase (A-cluster)"]
    L["CO (from CO2 reduction)"] --> K
    M["CoA-SH"] --> K
    K --> N["Acetyl-CoA"]
    O["[4Fe-4S] Cluster"] -.-> G

    style G fill:#ff9999
    style J fill:#99ccff
    style N fill:#ffcc99
```
