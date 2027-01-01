def calculate_parity(counts):
    
    total_shots = sum(counts.values())
    parity_sum = 0
    
    for bitstring, count in counts.items():
        # Count number of 1s in the bitstring
        one = bitstring.count('1')
        parity = -1 if one % 2 else 1
        parity_sum += parity * count

    return parity_sum / total_shots #returns exepctation value of parity
