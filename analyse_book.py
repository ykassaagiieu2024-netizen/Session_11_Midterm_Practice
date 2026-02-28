def word_frequency(book_filename):
    word_dict = {}
    special_char = ",?.!;”’:\n"
    with open(book_filename, encoding = "utf-8") as f:
        for line in f:
            for c in special_char:
                line = line.replace(c, "")
            line = line.lower() # remove uppercase
            words = line.split(" ")
            for word in words:
                if word not in word_dict:
                    word_dict[word] = 1
                else:
                    word_dict[word] += 1

           #  word_dict[word] = word_dict.get(word, 0) + 1 same as the one above with if/else
    return word_dict

word_dict = word_frequency("book.txt")
print(word_dict)
print(len(word_dict))

def get_frequent_words(word_dict):
    freq_dict = {}
    freq = list(word_dict.values())
    freq.sort(reverse=True)
    freq = freq[:10] # slice first 10
    for frequency in freq:
        for k in word_dict:
            if word_dict[k] == frequency:
                freq_dict[k] = frequency
    return freq_dict