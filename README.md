# GISniffer.3.1

# SeqWordSniffer

**SeqWordSniffer** is a Python 3 program for identifying genomic islands (GIs) and mobile genetic elements (MGEs) in bacterial genomes using oligonucleotide composition analysis.

**Author:** Oleg N. Reva
**Contact:** [oleg.reva@up.ac.za](mailto:oleg.reva@up.ac.za)
**Version:** 3.1
**Date:** August 23, 2026

## Requirements

* Python 3
* BLASTN, if BLAST-based filtering options are enabled
* Input genome sequences in GenBank (`.gbk`, `.gb`, `.genbank`) or FASTA format

## Input Files

By default, SeqWordSniffer processes genome files located in the `input` folder.

> **Important:** Each input file must contain a **single genome sequence**. Files containing multiple sequences will be ignored.

The distributed `input` folder contains seven example GenBank files of *Staphylococcus aureus*. Remove these files before analysing your own genomes, unless you want to use them for testing.

## Basic Usage

To process all supported GenBank and/or FASTA files in the default `input` folder:

```bash
python run.py
```

Results are written to the `output` folder.

## Using a Project Folder

The `-p` option specifies a project subfolder within the input and output directories.

For example:

```bash
python run.py -p Salmonella
```

uses:

```text
input/Salmonella
```

as the input directory and writes the results to:

```text
output/Salmonella
```

This option is useful for keeping analyses of different genome datasets separate.

You can combine `-p` with custom input and output directories:

```bash
python run.py -p Salmonella -i data -o results
```

In this case, the program uses:

```text
data/Salmonella
```

for input and:

```text
results/Salmonella
```

for output.

## Command-Line Help

To display the help information:

```bash
python run.py -h
```

or:

```bash
python run.py --help
```

To display the program version:

```bash
python run.py -V
```

or:

```bash
python run.py --version
```

To open the interactive parameter menu:

```bash
python run.py -M
```

or:

```bash
python run.py --menu
```

> **Warning:** SeqWordSniffer was translated from Python 2 to Python 3. Not all functionality available through the interactive menu has been fully verified.

## Command-Line Arguments

The general command syntax is:

```bash
python run.py [arguments]
```

Available arguments are:

| Argument | Values       | Default                 | Description                                                    |
| -------- | ------------ | ----------------------- | -------------------------------------------------------------- |
| `-p`     | folder name  | none                    | Project subfolder within the input and output folders.         |
| `-i`     | folder name  | `input`                 | Input folder containing genome files.                          |
| `-o`     | folder name  | `output`                | Output folder where results are stored.                        |
| `-u`     | `yes` / `no` | `yes`                   | Use BLASTN to filter rrn clusters.                             |
| `-n`     | `yes` / `no` | `no`                    | Use BLASTN to search for tRNA genes at genomic island borders. |
| `-l`     | integer      | `8000`                  | Main sliding-window length.                                    |
| `-b`     | integer      | `2000`                  | Large sliding-window step.                                     |
| `-m`     | integer      | `500`                   | Medium sliding-window step.                                    |
| `-s`     | integer      | `100`                   | Small sliding-window step.                                     |
| `-e`     | mode         | `Contrasting/Iteration` | Genomic-island border refinement method.                       |
| `-f`     | format       | `no`                    | Save detected genomic island sequences.                        |
| `-v`     | `yes` / `no` | `yes`                   | Save an SVG plot of the analysis.                              |

### Refinement Modes

The `-e` argument accepts the following values:

```text
No
Contrasting
Iteration
Contrasting/Iteration
```

For example:

```bash
python run.py -e Contrasting
```

### Saving Genomic Island Sequences

The `-f` argument controls whether detected genomic island sequences are saved separately.

Available values are:

```text
no
fasta
gbk
gbk+fasta
```

For example:

```bash
python run.py -f gbk+fasta
```

saves genomic island sequences in both GenBank and FASTA formats.

## Examples

Analyse all genome files in the default `input` directory using the default settings:

```bash
python run.py
```

Analyse genomes belonging to the `Salmonella` project:

```bash
python run.py -p Salmonella
```

Use custom input and output directories:

```bash
python run.py -i genomes -o results
```

Analyse a project using custom sliding-window parameters:

```bash
python run.py -p Salmonella -l 10000 -b 2500 -m 500 -s 100
```

Disable BLASTN filtering of rrn clusters:

```bash
python run.py -p Salmonella -u no
```

Search for tRNA genes at genomic island borders:

```bash
python run.py -p Salmonella -n yes
```

Save detected genomic islands in both GenBank and FASTA formats:

```bash
python run.py -p Salmonella -f gbk+fasta
```

Run the analysis without generating an SVG plot:

```bash
python run.py -p Salmonella -v no
```

## Directory Structure

A typical project directory can be organised as follows:

```text
SeqWordSniffer/
├── run.py
├── lib/
│   ├── cli.py
│   └── ...
├── input/
│   └── Salmonella/
│       ├── genome_01.gbk
│       ├── genome_02.gbk
│       └── genome_03.fasta
└── output/
    └── Salmonella/
```

When the following command is executed:

```bash
python run.py -p Salmonella
```

SeqWordSniffer reads genome files from `input/Salmonella` and stores the resulting files in `output/Salmonella`.

## Notes

* Input files must contain only **one genome sequence per file**.
* GenBank and FASTA genome files can be analysed.
* Files containing multiple sequences are ignored.
* BLASTN must be available if BLAST-dependent functionality is enabled.
* The output directory is created automatically when required.
* The interactive menu contains functionality inherited from the original Python 2 implementation and has not yet been fully verified under Python 3.

## License

Please refer to the license distributed with the SeqWordSniffer source code for terms of use.
