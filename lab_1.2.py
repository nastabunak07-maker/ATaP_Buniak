def count_words(sentence: str) -> int:
    words = sentence.split()
    return len(words)
def main():
    sentence = input("Введіть речення: ")
    n = count_words(sentence)
    print(f"Кількість слів у введеному реченні: {n}")
if __name__ == "__main__":
    main()
