def count_passing(scores, cutoff):
    count = 0
    for i in range(1, len(scores)):
        if scores[i] > cutoff:
            count += 1
    return count

print(count_passing([70, 85, 65, 90], 70))

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
