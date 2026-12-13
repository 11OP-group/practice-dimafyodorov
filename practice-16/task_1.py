unique_words = {s for s in input().split()}

print(f"Количество: {len(unique_words)}")
print("Слова:", *sorted(unique_words), sep=" ")
