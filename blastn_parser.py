#!/usr/bin/env python3
# blastn_parser.py
# Parse a BLASTN output file and report the query ID, query length, and the
# accession, length and score of the first ten alignments.

import re

filename = "example_blast.txt"

with open(filename, 'r') as blastfile:
    lines = blastfile.readlines()

query_id = ""
query_length = ""

for i, line in enumerate(lines):
    line = line.strip()
    if line.startswith("Query="):
        query_id_match = re.search(r"Query=\s*(\S+)", line)
        if query_id_match:
            query_id = query_id_match.group(1)
        for next_line in lines[i+1:i+5]:
            next_line = next_line.strip()
            length_match = re.search(r"Length=(\d+)", next_line)
            if length_match:
                query_length = length_match.group(1)
                break
        break

print("Query ID: {0}".format(query_id))
print("Query Length: {0}".format(query_length))
print()

alignment_count = 0

for i, line in enumerate(lines):
    line = line.strip()
    if line.startswith(">") and alignment_count < 10:
        acc_match = re.search(r">(.*?\|.*?\|)", line)
        if acc_match:
            accession = acc_match.group(1)
        else:
            accession = "N/A"

        length = "N/A"
        score = "N/A"

        for next_line in lines[i+1 : i+6]:
            next_line = next_line.strip()
            length_match = re.search(r"Length\s*=\s*(\d+)", next_line)
            if length_match:
                length = length_match.group(1)
            score_match = re.search(r"Score\s*=\s*(\d+)", next_line)
            if score_match:
                score = score_match.group(1)
            if length != "N/A" and score != "N/A":
                break

        alignment_count += 1
        print("Alignment #{0}: Accession = {1} (Length = {2}, Score = {3})".format(
            alignment_count, accession, length, score))
