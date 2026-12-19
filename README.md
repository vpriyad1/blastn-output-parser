# blastn-output-parser

Parse a BLASTN output file and report the query information and top alignments
in a fixed format. Python 3, standard library only.

The program reads the query sequence ID and query length from the header of a
BLASTN report, then parses the significant alignments and reports the accession,
length and score for the first ten hits:

```
Query ID: ActualQueryID
Query Length: ActualQueryLength

Alignment #1: Accession = ref|XM_005094338.1| (Length = 2377, Score = 1098)
```

Every value is pulled with regular expressions rather than by counting lines or
character positions, so the program runs against any BLASTN report with the same
structure, not only the file it was written for. The accession is captured from
between the first pair of pipe symbols; length and score are found by searching
the lines following each `>` marker and stopping once both are located.

## Usage

```
python3 blastn_parser.py
```

Expects a BLASTN output file named `example_blast.txt` in the working directory.

## Background

Written for AS.410.634 Practical Computer Concepts for Bioinformatics in the
M.S. Bioinformatics program at Johns Hopkins University.
