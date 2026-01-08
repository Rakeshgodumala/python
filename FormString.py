def form_alternating_string():
    # Read the binary string
    s = input().strip()
    n = len(s)

    # Read the array of integers
    v = list(map(int, input().split()))

    # Initialize variables
    res = 0
    lw = int(s[0])  # Last character in the alternating sequence
    lwv = v[0]      # Worth of the last character in the alternating sequence

    # Process the string and array
    for i in range(1, n):
        if int(s[i]) == lw:
            # If the character is the same as the previous in alternating sequence
            res += min(lwv, v[i])  # Add the smaller worth to result
            lwv = max(lwv, v[i])  # Keep the larger worth for alternating string
        else:
            # If the character alternates
            lw = int(s[i])
            lwv = v[i]

    # Output the result
    print(res)

# Example usage
# Input: 
# 100101110110
# 5 19 8 7 6 15 4 3 2 1 10 8
# Output: 16
form_alternating_string()
