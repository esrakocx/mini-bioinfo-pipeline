
# Mini Bioinformatics Pipeline – Long-read FASTQ Quality Analysis

## Project Overview

This project implements a small bioinformatics pipeline for exploratory quality analysis of long-read sequencing data provided in FASTQ format.

The pipeline performs the following steps:

1. Runs a long-read quality control tool (NanoPlot)
2. Calculates custom per-read metrics:
   - GC content
   - Read length
   - Mean read quality score
3. Generates exploratory plots to visualize:
   - GC content distribution
   - Read length distribution
   - Quality score distribution
4. Computes summary statistics for the dataset.

The goal of this analysis is to assess whether the sequencing data is of sufficient quality for downstream analysis such as read alignment.

---

# Repository Structure

mini-bioinfo-pipeline/

data/
  barcode77.fastq

results/
  nanoplot/
  plots/
  read_metrics.csv

scripts/
  calculate_metrics.py
  plot_metrics.py

workflow/
  Snakefile

envs/
  environment.yml

README.md

---

# Requirements

The pipeline uses:

- Python
- Snakemake
- NanoPlot
- pandas
- matplotlib

All dependencies are provided in the Conda environment file.

---

# Installation

Create the conda environment:

conda env create -f envs/environment.yml
conda activate mini_bioinfo

---

# Input Data

Place the FASTQ file in the data/ directory.

Example:

data/barcode77.fastq

---

# Running the Pipeline

Run the complete workflow with:

snakemake -s workflow/Snakefile --cores 1

This command will automatically execute the following steps:

1. Run NanoPlot for long-read quality control
2. Compute per-read metrics using Python
3. Generate summary statistics
4. Create plots describing the dataset

---

# Output Files

The results will be generated inside the results/ directory.

Main outputs include:

results/
  nanoplot/                     # NanoPlot QC report
  read_metrics.csv              # Per-read calculated metrics
  plots/
    gc_content_distribution.png
    read_length_distribution.png
    quality_score_distribution.png
    summary_statistics.csv

---

# Exploratory Data Analysis

Three key metrics were calculated for each sequencing read:

### 1. GC Content
The GC content distribution is approximately normal and centered around ~53%, suggesting no strong GC bias or contamination.

### 2. Read Length
The read length distribution is strongly right-skewed, which is expected for long-read sequencing data. Most reads are short-to-medium length, while a smaller number of reads are very long.

The longest read observed in the dataset was approximately 686 kb.

### 3. Read Quality
The mean read quality is around Q9–Q18 depending on metric calculation, which is typical for raw Oxford Nanopore long-read data.

Approximately 48.6% of reads are above Q10, which indicates acceptable sequencing quality for downstream analysis.

---

# Interpretation of the Plots

The generated plots suggest that:

- GC content is consistent and normally distributed
- Read length distribution follows the expected pattern for long-read sequencing
- Quality scores fall within the typical range for Nanopore data

Additionally, scatter plots comparing read length and quality show that longer reads tend to have slightly lower quality scores, which is a known characteristic of long-read sequencing technologies.

---

# Recommendation for Next Steps

Based on the exploratory quality analysis:

- No major abnormalities were detected in the sequencing data.
- GC content does not show strong bias.
- Read length distribution is consistent with long-read sequencing.
- Quality scores are within the expected range.

Therefore, the dataset appears suitable for downstream processing such as:

- read alignment to a reference genome
- genome assembly
- variant analysis

---

# Email Draft to Professor Kılıç

Dear Professor Kılıç,

I performed an exploratory quality analysis of the provided long-read FASTQ dataset before proceeding to alignment.

First, I ran a long-read quality control tool (NanoPlot) to assess the general characteristics of the sequencing run. I then implemented a small analysis pipeline that calculates three metrics for each read: GC content, read length, and mean read quality score. Using these metrics, I generated several plots to visualize the distributions of these values.

The GC content distribution is approximately normal and centered around 53%, suggesting that there is no strong GC bias or evidence of contamination in the dataset. The read length distribution is right-skewed, which is expected for long-read sequencing technologies such as Oxford Nanopore. Most reads are relatively short, while a smaller number of reads reach much longer lengths.

The read quality scores are generally within the typical range for raw Nanopore data. The plots also show that longer reads tend to have slightly lower quality scores, which is a common pattern observed in long-read sequencing.

Overall, the data appears consistent and suitable for downstream analyses such as read alignment.

Best regards,
Esra

Note: The raw FASTQ file is not included in this repository due to GitHub file size limitations.
