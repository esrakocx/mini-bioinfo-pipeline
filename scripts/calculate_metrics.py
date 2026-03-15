import sys
import csv
import gzip

def open_fastq(file_path):
    if file_path.endswith(".gz"):
        return gzip.open(file_path, "rt")
    return open(file_path, "r")

def mean_quality(qual_string):
    scores = [ord(char) - 33 for char in qual_string.strip()]
    return sum(scores) / len(scores) if scores else 0

def gc_content(sequence):
    sequence = sequence.strip().upper()
    if len(sequence) == 0:
        return 0
    gc_count = sequence.count("G") + sequence.count("C")
    return (gc_count / len(sequence)) * 100

def main(input_fastq, output_csv):
    with open_fastq(input_fastq) as infile, open(output_csv, "w", newline="") as outfile:
        writer = csv.writer(outfile)
        writer.writerow(["read_id", "gc_content", "read_length", "mean_quality_score"])

        while True:
            header = infile.readline()
            if not header:
                break
            sequence = infile.readline().strip()
            plus = infile.readline()
            quality = infile.readline().strip()

            read_id = header.strip().replace("@", "")
            gc = gc_content(sequence)
            length = len(sequence)
            mean_q = mean_quality(quality)

            writer.writerow([read_id, round(gc, 2), length, round(mean_q, 2)])

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python calculate_metrics.py input.fastq output.csv")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])