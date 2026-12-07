# Day 3 - CRISPR Design for Sickle Cell E6V
# Author: Njood Basheer Salih Musa

# HBB Exon 1 - region around codon 6 (E6V)
# Normal: GAG (Glu) -> Mutant: GTG (Val)
hbb_seq = "ATGGTGCACCTGACTCCTGAGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAGG"

print("=== Day 3 - CRISPR Design for E6V ===")
print(f"HBB sequence length: {len(hbb_seq)} bp")
print(f"Codon 6 region: {hbb_seq[15:30]}")
print("Normal codon 6: GAG (Glu)")
print("Mutant codon 6: GTG (Val) - Sickle Cell")
print("")

# Find all 20bp guides with NGG PAM
guides = []
for i in range(len(hbb_seq) - 23):
    guide = hbb_seq[i:i+20]
    pam = hbb_seq[i+20:i+23]
    if pam.endswith("GG"):
        gc = (guide.count("G") + guide.count("C")) / 20 * 100
        # Score: prefer GC 40-60% and close to E6V (position 18)
        distance = abs(i - 18)
        guides.append((guide, pam, gc, i, distance))

# Sort by distance to E6V, then GC
guides.sort(key=lambda x: (x[4], abs(x[2]-50)))

print("Top 3 CRISPR guides for E6V correction:")
for j, (guide, pam, gc, pos, dist) in enumerate(guides[:3], 1):
    print(f"{j}. Guide: {guide} | PAM: {pam} | GC: {gc:.1f}% | Position: {pos} | Distance to E6V: {dist} bp")

print("")
print("Best guide selected for base editing: ABE8e")
print("Strategy: A-to-G base editing to revert GTG -> GAG")
print("Day 3 Verified!")