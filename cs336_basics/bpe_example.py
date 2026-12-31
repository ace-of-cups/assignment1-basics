def get_lexicographically_greater(previous_pair, x, y):
    if (previous_pair[0] + previous_pair[1] > x + y):
        return previous_pair
    else:
        return (x, y)

def bpe_example(corpus, n_merges):

    # intitialize vocab as a dictionary if index to bye :: index -> bytes
    vocab: dict[int, bytes] = {x: bytes([x]) for x in range(256)}

    # Pretokenization : Count and print term frequencies
    words = corpus.split()
    freq_table: dict[tuple[bytes,...], int] = {}
    for word in words:
        pre_token = tuple([char.encode("utf-8") for char in word])

        if not pre_token in freq_table:
            freq_table[pre_token] = 1
        else:
            freq_table[pre_token] += 1

    # Merges
    merges: list[bytes] = []

    for n in range(0, n_merges):
        print("=" * 50)
        pairs: dict[tuple[bytes,...], int]= {}
        greatest_pair_tuple = (b'',)
        greatest_pair_merge = (b'',)
        greatest_count = 0

        # Find most frequently occuring pair
        for pre_token, count in freq_table.items():
            for x, y in zip(pre_token, pre_token[1:]):

                # Count the occurence of each pair
                pair = x + y
                if not pair in pairs:
                    pairs[pair] = count
                else:
                    pairs[pair] += count

                # Keep track of the greatest pair
                pair_count = pairs[pair]
                
                if greatest_count < pair_count:
                    greatest_count = pair_count
                    greatest_pair_tuple = (x, y)
                    greatest_pair_merge = (x + y,)
                elif greatest_count == pair_count:
                    greatest_pair_tuple = get_lexicographically_greater(greatest_pair_tuple, x, y,)
                    greatest_pair_merge = (greatest_pair_tuple[0] + greatest_pair_tuple[1],)
 
        merges.append(greatest_pair_merge)
        print(f"\nGreater pair : {greatest_pair_merge}, count : {greatest_count}")

        # substitute greatest pair in merged sequences
        updated_pretokens: dict[tuple[bytes,...],int] = {}
        for pre_token, count in freq_table.items():
            updated_pretoken= pre_token
            x, y = greatest_pair_tuple
            for i in range(0, len(pre_token) - 1):
                if pre_token[i] == x and pre_token[i+1] == y:
                    updated_pretoken = pre_token[:i] + (greatest_pair_merge) + pre_token[i + 2:]
            updated_pretokens[updated_pretoken] = count                    
        freq_table = updated_pretokens
        print()
        print(f"Merged corpus:{freq_table}")

    print()
    print(f"Merges : {merges}")


#######################

corpus = """low low low low low
lower lower widest widest widest
newest newest newest newest newest newest"""

special_token = "<|endoftext|>" 

bpe_example(corpus, 6)
