import re

gtf_file = "GCF_009914755.1_T2T-CHM13v2.0_genomic.gtf"
out_file = "tx2gene.tsv"

# Regex to extract transcript_id and gene_id
re_transcript = re.compile(r'transcript_id "([^"]+)"')
re_gene = re.compile(r'gene_id "([^"]+)"')

with open(gtf_file, "r") as gtf, open(out_file, "w") as out:
    for line in gtf:
        # Skip comments
        if line.startswith("#"):
            continue

        fields = line.rstrip("\n").split("\t")
        if len(fields) < 9:
            continue

        feature = fields[2]
        attr = fields[8]

        # Only extract transcript entries
        if feature != "transcript":
            continue

        m_trans = re_transcript.search(attr)
        m_gene = re_gene.search(attr)

        if m_trans and m_gene:
            transcript_id = m_trans.group(1)
            gene_id = m_gene.group(1)
            out.write(f"{transcript_id}\t{gene_id}\n")

print("Done. Wrote tx2gene.tsv")
