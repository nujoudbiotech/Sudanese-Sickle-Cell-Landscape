# Day 5 - Biopython: Read Real FASTA File
# Author: Njood Basheer Salih Musa

try:
    from Bio import SeqIO
    from Bio.SeqUtils import gc_fraction
    print("Biopython is working! ✅")
    biopython_ok = True
except ImportError:
    print("Biopython not installed yet, using manual method")
    biopython_ok = False

print("\n=== Day 5 - Biopython FASTA Reader ===")

# Create a sample FASTA file first
with open("sickle_sample.fasta", "w") as f:
    f.write(">HBB_normal | Human Beta Globin Normal\n")
    f.write("ATGGTGCACCTGACTCCTGAGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAGG\n")
    f.write(">HBB_sickle | Human Beta Globin Sickle - E6V Mutation\n")
    f.write("ATGGTGCACCTGACTCCTGTGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAGG\n")

print("Created sickle_sample.fasta with 2 sequences")
print("")

if biopython_ok:
    # Read with Biopython - This is the professional way!
    for record in SeqIO.parse("sickle_sample.fasta", "fasta"):
        seq = str(record.seq)
        gc = gc_fraction(record.seq) * 100
        protein = str(record.seq.translate())
        print(f"ID: {record.id}")
        print(f"Description: {record.description}")
        print(f"Length: {len(seq)} bp")
        print(f"GC Content: {gc:.2f}%")
        print(f"Protein (first 10 aa): {protein[:10]}")
        print(f"DNA (first 30): {seq[:30]}...")
        print("-" * 50)
else:
    print("Run: pip install biopython to use Biopython")

print("\nDay 5 Verified! You can now read real FASTA files!")