"""Summarize PP_3314 array signals in the GSE25512 physical matric-stress series."""
import csv
import gzip
from io import StringIO
from statistics import mean, stdev
from urllib.request import urlopen


FTP = "https://ftp.ncbi.nlm.nih.gov/geo"
PLATFORM = f"{FTP}/platforms/GPL11nnn/GPL11234/soft/GPL11234_family.soft.gz"
MATRIX = f"{FTP}/series/GSE25nnn/GSE25512/matrix/GSE25512_series_matrix.txt.gz"


def download(url):
    with urlopen(url, timeout=45) as response:
        return gzip.decompress(response.read()).decode()


def table(text, section):
    data = text.split(f"!{section}_table_begin\n")[1].split(f"!{section}_table_end")[0]
    return csv.DictReader(StringIO(data), delimiter="\t")


def summarize():
    spots = {r["ID"]: r["ProbeName"] for r in table(download(PLATFORM), "platform")
             if r["ORF"] == "PP_3314"}
    matrix = download(MATRIX)
    title_line = next(line for line in matrix.splitlines() if line.startswith("!Sample_title\t"))
    titles = next(csv.reader([title_line], delimiter="\t"))[1:]
    rows = table(matrix, "series_matrix")
    labels = dict(zip(rows.fieldnames[1:], titles, strict=True))
    signals = {r["ID_REF"]: r for r in rows if r["ID_REF"] in spots}
    if not spots or signals.keys() != spots.keys():
        raise ValueError("Platform and matrix must identify the same PP_3314 spots")
    groups = ["Control at -0.5 kPa C", "4 hr at -0.4 MPa P", "24 hr at -0.4 MPa P",
              "72 hr at -0.4 MPa P"]
    control_mean = None
    print("Spot IDs and probe names:", ", ".join(f"{k} ({v})" for k, v in spots.items()))
    print("Group\tSamples\tMean signal\tSample SD\tDifference from control\tArray signals")
    for group in groups:
        columns = [key for key, label in labels.items() if label.startswith(group)]
        if len(columns) < 2:
            raise ValueError(f"At least two arrays are needed for a sample SD in {group}")
        # Average the spots within each biological sample before comparing arrays.
        per_array = {col: mean(float(row[col]) for row in signals.values()) for col in columns}
        group_mean = mean(per_array.values())
        if control_mean is None:
            control_mean = group_mean
        array_values = ", ".join(f"{col}={value:.3f}" for col, value in per_array.items())
        print(f"{group}\t{len(columns)}\t{group_mean:.3f}\t{stdev(per_array.values()):.3f}"
              f"\t{group_mean - control_mean:.3f}\t{array_values}")


if __name__ == "__main__":
    summarize()
