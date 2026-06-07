seq1 = input("ENTER THE FIRST SEQUENCE:")
seq2 = input("ENTER THE SECOND SEQUENCE:")

if len(seq1) != len(seq2):
    print("THE SEQUENCES ARE NOT THE SAME LENGTH")
else:
    match = 0

    for i in range(len(seq1)):
        if seq1[i]==seq2[i]:
            match += 1

similarity = match/len(seq1)*100
print("THE SEQUENCES ARE", similarity, "%",)
