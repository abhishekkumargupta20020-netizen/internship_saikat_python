from collections import Counter

with open("textfile.txt", "r") as file:
    text = file.read()

lines = text.splitlines()
words = text.split()
characters = len(text)

word_frequency = Counter(words)

print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", characters)
print("\nTop 5 most common words:")
for word, count in word_frequency.most_common(5):
    print(f"{word}: {count}")
