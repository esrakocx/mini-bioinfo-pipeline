# 🧬 Mini Bioinformatics Pipeline
### Long-read FASTQ Quality Analysis

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![Snakemake](https://img.shields.io/badge/Snakemake-workflow-green?style=flat-square)
![NanoPlot](https://img.shields.io/badge/NanoPlot-QC-orange?style=flat-square)
![Status](https://img.shields.io/badge/status-complete-brightgreen?style=flat-square)

A lightweight bioinformatics pipeline for exploratory quality assessment of long-read (Oxford Nanopore) sequencing data in FASTQ format — designed as a pre-alignment QC step.

---

## Overview

The pipeline performs the following steps in sequence:

| Step | Description |
|------|-------------|
| 1️ | Run **NanoPlot** for long-read QC |
| 2️ | Calculate per-read **GC content**, **read length**, and **mean quality score** |
| 3️ | Generate **exploratory plots** for all three metrics |
| 4️ | Compute **summary statistics** for the dataset |

The goal is to assess whether the sequencing data is of sufficient quality for downstream analyses such as read alignment, genome assembly, or variant calling.

> **Note:** The raw FASTQ file is not included in this repository due to GitHub file size limitations.

---

## Repository Structure

```
mini-bioinfo-pipeline/
│
├── data/
│   └── barcode77.fastq          # Input FASTQ file (not tracked by Git)
│
├── results/
│   ├── nanoplot/                # NanoPlot QC report
│   ├── plots/                   # Generated distribution plots
│   └── read_metrics.csv         # Per-read metrics table
│
├── scripts/
│   ├── calculate_metrics.py     # Computes GC content, length, quality
│   └── plot_metrics.py          # Generates distribution plots
│
├── workflow/
│   └── Snakefile                # Snakemake workflow definition
│
├── envs/
│   └── environment.yml          # Conda environment specification
│
└── README.md
```

---

## Requirements

| Tool | Purpose |
|------|---------|
| Python ≥ 3.8 | Core scripting |
| Snakemake | Workflow management |
| NanoPlot | Long-read QC |
| pandas | Data handling |
| matplotlib | Plotting |

All dependencies are specified in `envs/environment.yml`.

---

## Installation

**1. Clone the repository**
```bash
git clone https://github.com/your-username/mini-bioinfo-pipeline.git
cd mini-bioinfo-pipeline
```

**2. Create and activate the Conda environment**
```bash
conda env create -f envs/environment.yml
conda activate mini_bioinfo
```

---

## Usage

**Place your FASTQ file in the `data/` directory:**
```
data/barcode77.fastq
```

**Run the complete pipeline with Snakemake:**
```bash
snakemake -s workflow/Snakefile --cores 1
```

This single command automatically executes all four steps of the pipeline.

---

## Output Files

All results are written to the `results/` directory:

```
results/
├── nanoplot/                          # Full NanoPlot QC report (HTML + plots)
├── read_metrics.csv                   # Per-read: GC content, length, quality
└── plots/
    ├── gc_content_distribution.png
    ├── read_length_distribution.png
    ├── quality_score_distribution.png
    └── summary_statistics.csv
```

---

## Results & Interpretation

### GC Content
- Distribution is **approximately normal**, centered around **~53%**
- No strong GC bias or evidence of contamination detected

### Read Length
- Distribution is **right-skewed**, as expected for long-read sequencing
- Most reads are short-to-medium length; a smaller subset reaches very long lengths
- Longest read observed: **~686 kb**

### Read Quality
- Mean quality falls in the **Q9–Q18** range, typical for raw Nanopore data
- **~48.6% of reads are above Q10**, indicating acceptable quality for downstream analysis
- Longer reads tend to have slightly lower quality scores — a known characteristic of long-read technologies

---

## Recommendation for Next Steps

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

## Email Draft to Professor Kılıç

Dear Professor Kılıç,

I performed an exploratory quality analysis of the provided long-read FASTQ dataset before proceeding to alignment.

First, I ran a long-read quality control tool (NanoPlot) to assess the general characteristics of the sequencing run. I then implemented a small analysis pipeline that calculates three metrics for each read: GC content, read length, and mean read quality score. Using these metrics, I generated several plots to visualize the distributions of these values.

The GC content distribution is approximately normal and centered around 53%, suggesting that there is no strong GC bias or evidence of contamination in the dataset. The read length distribution is right-skewed, which is expected for long-read sequencing technologies such as Oxford Nanopore. Most reads are relatively short, while a smaller number of reads reach much longer lengths.

The read quality scores are generally within the typical range for raw Nanopore data. The plots also show that longer reads tend to have slightly lower quality scores, which is a common pattern observed in long-read sequencing.

Overall, the data appears consistent and suitable for downstream analyses such as read alignment.

Best regards,
Esra

