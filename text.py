import string
from collections import Counter

# Stopwords
stopwords = {
    "the", "is", "am", "are", "was", "were",
    "a", "an", "and", "or", "to", "of",
    "in", "on", "for", "with", "at", "by",
    "this", "that", "it"
}

# Input Paragraph
text = input("Enter a paragraph:\n")

# Count Sentences
sentences = [s.strip() for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
sentence_count = len(sentences)

# Remove Punctuation
clean_text = text.lower().translate(
    str.maketrans("", "", string.punctuation)
)

# Split into Words
words = clean_text.split()

# Total Word Count
total_words = len(words)

# Remove Stopwords
filtered_words = [word for word in words if word not in stopwords]

# Frequent Words
word_freq = Counter(filtered_words)
top_5_words = word_freq.most_common(5)

# Average Sentence Length
avg_sentence_length = total_words / sentence_count if sentence_count > 0 else 0

# Display Results
print("\n===== TEXT ANALYSIS REPORT =====")
print("Total Words:", total_words)
print("Total Sentences:", sentence_count)
print("Average Sentence Length:", round(avg_sentence_length, 2))

print("\nTop 5 Frequent Words:")
for word, count in top_5_words:
    print(f"{word} : {count}")

# Export Results to File
with open("analysis_report.txt", "w") as file:
    file.write("===== TEXT ANALYSIS REPORT =====\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Sentences: {sentence_count}\n")
    file.write(f"Average Sentence Length: {round(avg_sentence_length, 2)}\n\n")

    file.write("Top 5 Frequent Words:\n")
    for word, count in top_5_words:
        file.write(f"{word} : {count}\n")

print("\nResults exported to analysis_report.txt")