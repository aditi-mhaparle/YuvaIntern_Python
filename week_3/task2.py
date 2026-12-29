
def analyze_sentence(sentence):

    words = sentence.split()
    total_words = len(words)

    longest_word = max(words, key=len)

    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] = word_count[word] + 1
        else:
            word_count[word] = 1

    return total_words, longest_word, word_count


sentence = input("Enter a sentence: ")

total, longest, frequency = analyze_sentence(sentence)

print("\nTotal Number of Words:", total)
print("Longest Word:", longest)

print("\nWord Frequency:")

for word, count in frequency.items():
    print(word, ":", count)
