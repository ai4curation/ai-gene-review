# Curation Notes — human `B3GAT2` (`UniProtKB:Q9NPZ5`)

## 2027-01-01 — Batch 94 (`PANTHER:PTHR10896` / `PTHR10896:SF8`) Curation

### 1. Acceptor Specificity & Paralog Separation (`B3GAT2` / GlcAT-S vs `B3GAT1` & `B3GAT3`)
- Human `B3GAT2` (`Q9NPZ5`, **323 aa**, SV 2; transmembrane helix `3..23`, uridine-binding `Tyr89`/`Asp118`, diphosphate-binding `Arg155`/`Arg160`, Mn2+-binding `185-DDD-187`, catalytic base `Glu273`, donor loop `Arg302`, acceptor pocket `Glu218`/`Trp234`/`Ala309`) encodes **GlcAT-S** (formerly GlcAT-D; `PMID:12522689`, `PMID:15470230`, `PMID:16897771`, `PDB:2D0J`).
- Unlike `B3GAT1` (`Phe245`/`Val320`), `B3GAT2` (`Trp234`/`Ala309`) transfers beta-1,3-GlcA onto **both** type II `Galbeta1-4GlcNAc` (`GO:0046987`) and type I `Galbeta1-3GlcNAc` (lacto-*N*-biose, proposed as a new GO term under `GO:0015020`) on glycoproteins and paragloboside glycolipids, and tolerates bisecting GlcNAc (`PMID:15470230`, `PMID:16897771`, `PMID:34500611`).
- Although recombinant GlcAT-S shows trace in vitro activity on artificial linkage oligosaccharides (`PMID:12522689`), `B3gat1`/`B3gat2` double-knockout mice retain aggrecan GAG-linkage glucuronylation (`PMID:26659409`) and `B3gat3` deletion alone abolishes embryonic CS/HS synthesis (`PMID:20164174`). All `GO:0015018` and `GO:0050650` annotations are therefore `REMOVE`d (quoting `B3GAT2-phylo.yaml`, which exposes `RGD:620903` rat `B3gat2` as a mis-curated PAINT seed for `GO:0015018`).

### 2. Root Organelle Rule & Affinage Audit
- `GO:0005794` (*Golgi apparatus*, `IEA`) is `ACCEPT`ed alongside `GO:0000139` (*Golgi membrane*) per the root organelle policy.
- `B3GAT2-deep-research-affinage.md` is audited in `reference_review` with `CONFIRMED` `WRONG_TERM` `source_defects` rejecting `GO:0140096` (*catalytic activity, acting on a protein*) and `goslim_generic` `GO:0016740`.
