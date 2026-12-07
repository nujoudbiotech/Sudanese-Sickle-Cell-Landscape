# Day 4 - Find Mutations: Normal vs Sickle Cell Patient
# Author: Njood Basheer Salih Musa

normal = "ATGGTGCACCTGACTCCTGAGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAGG"
patient = "ATGGTGCACCTGACTCCTGTGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAGG"

print("=== Day 4 - Find Mutations ===")
print(f"Normal length: {len(normal)} bp")
print(f"Patient length: {len(patient)} bp")
print("")

mutations = []
for i in range(len(normal)):
    if normal[i] != patient[i]:
        mutations.append((i, normal[i], patient[i]))

print(f"Found {len(mutations)} mutation(s):")
for pos, ref, alt in mutations:
    codon_num = pos // 3 + 1
    print(f"- Position {pos}: {ref} -> {alt} | Codon {codon_num}")
    # Check if it's E6V
    if pos == 20:
        print("  >>> This is E6V! GAG (Glu) -> GTG (Val) - Sickle Cell Mutation")

print("")
# Calculate similarity
same = len(normal) - len(mutations)
similarity = same / len(normal) * 100
print(f"Similarity: {similarity:.2f}%")
print(f"Difference: {100-similarity:.2f}%")
print("")

if mutations:
    print("Diagnosis: Sickle Cell Trait / Disease - HbS present")
else:
    print("Diagnosis: Normal - No mutation found")

print("Day 4 Verified!")