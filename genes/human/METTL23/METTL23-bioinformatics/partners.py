"""Extract METTL23 GOA interaction partners from the primary Cloutier Table S1."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import sys
import xlrd

PARTNERS={"HSPA5","HSP90B1","UGGT1","UGGT2"}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook",type=Path)
    book=parser.parse_args().workbook
    sheet=xlrd.open_workbook(book).sheet_by_index(0)
    writer=csv.writer(sys.stdout,delimiter="\t",lineterminator="\n")
    writer.writerow(["PMID:23349634 Table S1","SHA256",sha256(book.read_bytes()).hexdigest()])
    writer.writerow(["worksheet row",*sheet.row_values(0)])
    found=set()
    for i in range(1,sheet.nrows):
        row=sheet.row_values(i)
        if row[0]=="METTL23" and row[1] in PARTNERS:
            writer.writerow([i+1,*row])
            found.add(row[1])
    if found!=PARTNERS:
        raise ValueError("Some requested partners were absent: "+str(PARTNERS-found))

if __name__=="__main__":
    main()
