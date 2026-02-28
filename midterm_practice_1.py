### Write a function that takes the name of a text file as a parameter.
### Print out the 3-letter words that start with “b”.

# We are going to download Pride and Prejudice from Project Gutenberg (PLain Text file)

import requests

def download_book(url):
    """
    download a book given a url
    :param url: the url containing the book
    :return: None
    """
    print(url)
    response = requests.get(url)
    print(response.status_code)
    with open('book.txt', 'w') as f:
        f.write(response.text)

# download_book("https://www.gutenberg.org/cache/epub/1342/pg1342.txt")
# We put it with hashtag after downloading bc we don't want to download the book each time we run the code.


## With this code, we can download a book and will create a .txt file
# in https world, 200 means success and 400 means error

# def get_3_letter_words(book_file):
    """
    Read contents of the book file and print 3 letter words starting with B
    :param book_file: The filename of the book file
    :return: None
    """
  #  unique_words = []
  #  with open(book_file) as f:
     #   for line in f:
    #        words = line.split()
    #        for word in words:
    #            if word not in unique_words and len(word) == 3 and word[0] == "b":
     #               unique_words.append(word)
  #  print(f"We have {len(unique_words)} unique words")
   # print(unique_words)

#get_3_letter_words("book.txt")

# We get the following returns
# We have 17 unique words
# ['but', 'be,', 'bad', 'bit', 'be.', 'beg', 'boy', 'buy', 'bye', 'bid', 'be;', 'be?', 'bow', 'be!', 'by.', 'by,', 'bed']

# we want to remove the special characters

def get_3_letter_words(book_file):
    """
    Read contents of the book file and print 3 letter words starting with B
    :param book_file: The filename of the book file
    :return: None
    """
    unique_words = []
    special_chars = ",?.!;"
    with open(book_file) as f:
        for line in f:
            for c in special_chars:
                line = line.replace(c, "")
            words = line.split()
            for word in words:
                if word not in unique_words and len(word) == 3 and word[0] == "b":
                    unique_words.append(word)
    print(f"We have {len(unique_words)} unique words")
    print(unique_words)

get_3_letter_words("book.txt")

# Now, the result is correct

def get_5_letter_words(book_file):
    """
    Read contents of the book file and print 3 letter words starting with B
    :param book_file: The filename of the book file
    :return: None
    """
    unique_words = []
    special_chars = ",?.!;”’"
    with open(book_file) as f:
        for line in f:
            for c in special_chars:
                line = line.replace(c, "")
            words = line.split()
            for word in words:
                if word not in unique_words and len(word) == 5 and word[0] == "l":
                    unique_words.append(word)
    print(f"We have {len(unique_words)} unique words")
    print(unique_words)

get_5_letter_words("book.txt")