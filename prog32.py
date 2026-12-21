
def countDigits(n, k):
    freq = [0] * 10

    # Count frequency of each digit
    if n == 0:
        freq[0] = 1

    while n > 0:
        digit = n % 10
        freq[digit] += 1
        n = n // 10

    # Find digits appearing at least k times
    result = []

    for i in range(10):
        if freq[i] >= k:
            result.append(i)

    return result
