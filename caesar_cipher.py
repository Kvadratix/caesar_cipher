EN_LOWER = "abcdefghijklmnopqrstuvwxyz"
EN_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
RU_LOWER = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
RU_UPPER = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

def get_word_letter_count(word):
    """Считает количество букв в слове без учёта знаков препинания (твоя логика)."""
    letters_only = ""
    for char in word:
        if char in EN_LOWER or char in EN_UPPER or char in RU_LOWER or char in RU_UPPER:
            letters_only += char
    return len(letters_only)

def transform_word(word, mode="encrypt"):
    """Шифрует или расшифровывает одно слово со сдвигом на длину его букв."""
    shift = get_word_letter_count(word)
    if mode == "decrypt":
        shift = -shift

    result_word = ""
    for char in word:
        if char in EN_LOWER:
            idx = (EN_LOWER.index(char) + shift) % len(EN_LOWER)
            result_word += EN_LOWER[idx]
        elif char in EN_UPPER:
            idx = (EN_UPPER.index(char) + shift) % len(EN_UPPER)
            result_word += EN_UPPER[idx]
        elif char in RU_LOWER:
            idx = (RU_LOWER.index(char) + shift) % len(RU_LOWER)
            result_word += RU_LOWER[idx]
        elif char in RU_UPPER:
            idx = (RU_UPPER.index(char) + shift) % len(RU_UPPER)
            result_word += RU_UPPER[idx]
        else:
            # Знаки препинания и цифры оставляем без изменений
            result_word += char
    return result_word

def process_text(text, mode="encrypt"):
    words = text.split()
    transformed_words = [transform_word(word, mode) for word in words]
    return " ".join(transformed_words)

def ask_mode():
    while True:
        choice = input("Выберите действие (1 — зашифровать, 2 — расшифровать): ").strip()
        if choice == "1":
            return "encrypt"
        elif choice == "2":
            return "decrypt"
        print("Ошибка ввода. Пожалуйста, введите 1 или 2.")

def ask_text():
    while True:
        text = input("Введите строку текста: ").strip()
        if text:
            return text
        print("Ошибка: строка не должна быть пустой.")

print("=== Шифр Цезаря со сдвигом на длину каждого слова ===")
selected_mode = ask_mode()
user_text = ask_text()

print(f"\nРезультат:\n{process_text(user_text, selected_mode)}")