# bioinformatics-scripts

Python scripts written during the M.S. Bioinformatics program at Johns Hopkins
University. Python 3, standard library only.

| Script | Course | What it does |
| --- | --- | --- |
| `blastn_parser.py` | AS.410.634 Practical Computer Concepts | Parses a BLASTN output file for the query ID and length, then reports the accession, length and score of the first ten alignments in a fixed format. Values are pulled with regular expressions rather than fixed positions, so it runs on any BLASTN file with the same structure. |

## Running

```
python3 blastn_parser.py     # expects example_blast.txt in the working directory
```

## Related repositories

- [gff3-feature-exporter](https://github.com/vpriyad1/gff3-feature-exporter) — extracts a feature's FASTA sequence from a GFF3 file by type and attribute
- [digestsim](https://github.com/vpriyad1/digestsim) — in silico restriction digest planner over a 718-enzyme REBASE database
- [glimmer3](https://github.com/vpriyad1/glimmer3) — benchmarking pipeline for the Glimmer3 gene predictor
