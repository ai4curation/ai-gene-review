# /// script
# requires-python = ">=3.11"
# dependencies = ["requests"]
# ///
"""Re-derive the public expression and mouse-knockout figures cited for KCNJ6 and adiposity.

Sources, queried at run time (nothing is hard-coded; an unreachable source is reported as such):
  * GTEx Portal API v2, bulk RNA-seq median TPM per tissue (dataset gtex_v8)
  * IMPC Solr cores: statistical-result (all tested parameters) and genotype-phenotype
    (significant calls) for mouse Kcnj6

Not attempted: the single-cell figures (CZ CELLxGENE census, GTEx snRNA-seq) quoted in the
OpenScientist adipose report. Those need the census API or large downloads and are left
unverified; this script does not pretend to check them.

Run:  uv run expression_check.py      Output: results/kcnj6_expression_check.json
"""
import json, sys, statistics
from pathlib import Path
import requests

OUT = Path(__file__).parent / "results"
OUT.mkdir(exist_ok=True)
res = {}

def get(url, **params):
    try:
        r = requests.get(url, params=params, timeout=90)
        r.raise_for_status()
        return r.json()
    except Exception as e:  # noqa: BLE001
        print(f"WARN {url}: {e!r}", file=sys.stderr)
        return None

# ---- GTEx bulk
g = get("https://gtexportal.org/api/v2/reference/gene", geneId="KCNJ6", gencodeVersion="v26", genomeBuild="GRCh38/hg38")
gencode = (g or {}).get("data", [{}])[0].get("gencodeId") if g and g.get("data") else None
if not gencode:
    res["gtex"] = "unavailable (gene lookup failed)"
else:
    d = get("https://gtexportal.org/api/v2/expression/medianGeneExpression", gencodeId=gencode, datasetId="gtex_v8", itemsPerPage=250)
    if not d or not d.get("data"):
        res["gtex"] = "unavailable"
    else:
        rows = sorted(((x["tissueSiteDetailId"], x["median"]) for x in d["data"]), key=lambda t: -t[1])
        med = dict(rows)
        adip = {k: v for k, v in med.items() if k.startswith("Adipose")}
        brain = {k: v for k, v in med.items() if k.startswith("Brain")}
        nonneural = [(k, v) for k, v in rows if not k.startswith("Brain") and k not in ("Pituitary", "Nerve_Tibial")]
        res["gtex"] = {
            "dataset": "gtex_v8", "gencode_id": gencode, "unit": d["data"][0].get("unit"), "n_tissues": len(rows),
            "top5": rows[:5], "adipose": adip, "brain_max": max(brain.items(), key=lambda t: t[1]),
            "pituitary": med.get("Pituitary"), "hypothalamus": med.get("Brain_Hypothalamus"),
            "highest_non_brain_non_pituitary_non_nerve": nonneural[0],
            "rank_of_adipose_subcutaneous": [k for k, _ in rows].index("Adipose_Subcutaneous") + 1 if "Adipose_Subcutaneous" in med else None,
            "ratio_max_brain_to_max_adipose": round(max(brain.values()) / max(adip.values()), 1) if adip and max(adip.values()) > 0 else None,
            "all_tissue_median_of_medians": round(statistics.median(med.values()), 4),
        }

# ---- IMPC
SOLR = "https://www.ebi.ac.uk/mi/impc/solr/"
st = get(SOLR + "statistical-result/select", q='marker_symbol:"Kcnj6"', rows=2000, wt="json",
         fl="parameter_name,parameter_stable_id,procedure_name,zygosity,p_value,effect_size,significant,status,sex,phenotyping_center")
gp = get(SOLR + "genotype-phenotype/select", q='marker_symbol:"Kcnj6"', rows=500, wt="json",
         fl="mp_term_name,mp_term_id,parameter_name,procedure_name,zygosity,p_value,sex,top_level_mp_term_name")
if not st or not gp:
    res["impc"] = "unavailable"
else:
    sd, gd = st["response"]["docs"], gp["response"]["docs"]
    body = [x for x in sd if "Body Composition" in (x.get("procedure_name") or "")]
    def tl(x):
        v = x.get("top_level_mp_term_name") or ["unassigned"]
        return v[0] if isinstance(v, list) else v
    from collections import Counter
    res["impc"] = {
        "statistical_results_total": st["response"]["numFound"],
        "distinct_parameters_tested": len({x.get("parameter_stable_id") for x in sd}),
        "zygosities": dict(Counter(x.get("zygosity") for x in sd)),
        "significant_genotype_phenotype_calls": gp["response"]["numFound"],
        "significant_calls_by_top_level_term": dict(Counter(tl(x) for x in gd).most_common()),
        "significant_calls_mentioning_adipose_or_fat": sorted({x.get("mp_term_name") for x in gd
                                                              if any(w in (x.get("mp_term_name") or "").lower() for w in ("adipos", "fat", "lean", "body weight", "body mass"))}),
        "body_composition_results": sorted(
            [{"parameter": x.get("parameter_name"), "zygosity": x.get("zygosity"), "sex": x.get("sex"),
              "p_value": x.get("p_value"), "effect_size": x.get("effect_size"), "significant": x.get("significant"), "status": x.get("status")}
             for x in body], key=lambda r: (r["parameter"] or "", str(r["sex"]))),
        "smallest_p_values": sorted([(x.get("p_value"), x.get("parameter_name")) for x in sd if x.get("p_value") is not None])[:5],
    }
res["single_cell"] = "not attempted; CELLxGENE census and GTEx snRNA-seq figures remain unverified"
(OUT / "kcnj6_expression_check.json").write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps(res, indent=1))
