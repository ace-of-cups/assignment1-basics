
def byte_encode(string: str) -> list[int]:
    string_bytes = string.encode("utf-8")
    indice_ = tuple(map(int, string_bytes))
    return indices

def byte_decode(indices: list[int]) -> str:
    string_bytes = bytes(indices)
    string = string_bytes.decode("utf-8")
    return string

def merge(pre_token: tuple[bytes, ...], pair: tuple[bytes,bytes]):
    x, y = pair
    for i in range(0, len(pre_token) - 1):
        if pre_token[i] == x and pre_token[i+1]:
            # this pre_token conains our pair of interest
            # build new tuple with slices of the old pre token
            # sandwiching our merged pair
            # that's our new pre_token 
            merged = x + y 
            pre_token = pre_token[:i] + (merged) + pre_token[i + 2:] 
    return pre_token

        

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
    print(freq_table)

    # Merges
    merges: list[bytes] = []

    for n in range(n_merges):

        pairs: dict[tuple[bytes,...], int]= {}
        greater_pair = ()
        greatest_count = 0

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
                if greatest_count <= pair_count:
                    greatest_count = pair_count
                    greatest_pair_tuple = (x, y)
                    greatest_pair_merge = (x + y,)
 
        merges.append(greatest_pair_merge)

        #substitute in merged sequences
        for pre_token, count in freq_table.items():
            for i in range(0, len(pre_token) - 1):
                if pre_token[i] == x and pre_token[i+1]:
                    # this pre_token conains our pair of interest
                    # build new tuple with slices of the old pre token
                    # sandwiching our merged pair
                    # that's our new pre_token 
                    pre_token = pre_token[:i] + (greatest_pair_merge) + pre_token[i + 2:]
                    print(pre_token)
                

        # missing steps : 
        #   merge the pairs in each pre_taken
    #for k, v in pairs.items():
    #    print(f"{k} : {v}")

    print()
    print(f"Greatest pair : {greatest_pair_merge}")
    print()
    print(f"Merges : {merges}")


#######################
#######################

corpus = """low low low low low
lower lower widest widest widest
newest newest newest newest newest newest"""

special_token = "<|endoftext|>" 

# intialize merges as empty string :: index1, index2 => merged index 
merges: dict[tuple[int, int], int] = {}

# intitialize vocab as a dictionary if index to bye :: index -> bytes
vocab: dict[int, bytes] = {x: bytes([x]) for x in range(256)}


bpe_example(corpus, 6)
