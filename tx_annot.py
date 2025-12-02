import csv
import re



gtf = "GCF_009914755.1_T2T-CHM13v2.0_genomic.gtf"
out = "tx_annot.tsv"

features = {}
colnames = []
with open(gtf) as f:
    for line in f:
        if line.startswith("#"):
            continue
        fields = line.strip().split("\t")
        if fields[2] != "transcript":
            continue
        
        attr_field = fields[8]
        attrs = {}
        attrs = {}
        pattern = re.compile(r'(\S+)\s+"([^"]+)"')
        for key, value in pattern.findall(attr_field):
            attrs[key] = value
        # for item in attr_field.split(";"):
        #     if item.strip() == "":
        #         continue

        #     print(item.strip().split(" "))
        #     key, value = item.strip().split(" ")
        #     attrs[key] = value.replace('"', '')
        tid = attrs.get("transcript_id")
        gid = attrs.get("gene_id")
        gname = attrs.get("gene_name", "")
        tname = attrs.get("transcript_name", "")
        ttype = attrs.get("transcript_biotype", attrs.get("gene_biotype", ""))

        features[tid] = [gid, gname, tname, ttype]
        # print("before: ")
        # print(features[tid])
        # if len(colnames) == 0:
        #     colnames = [attr for attr in attrs]
        
        # features[tid] = [attrs.get(attr) for attr in attrs]
        # print("after: ")
        # print(features[tid])

with open(out, "w", newline="") as fout:
    w = csv.writer(fout, delimiter="\t")
    w.writerow(["transcript_id", "gene_id", "gene_name", "transcript_name", "biotype"])
    # w.writerow(colnames)
    for tid, vals in features.items():
        w.writerow([tid] + vals)

print("Saved:", out)

