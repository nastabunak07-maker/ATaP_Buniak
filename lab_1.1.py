def main():
    try:
        code_input = input("Введіть код символу (наприклад, 65 або 0x41): ")
        if code_input.lower().startswith("0x"):
            code = int(code_input, 16)
        else:
            code = int(code_input)
        if 0 <= code <= 0x10FFFF:
            print(f"Код: {code} -> Символ: '{chr(code)}'")
        else:
            print("Помилка: код поза допустимим діапазоном Unicode (0..0x10FFFF).")
    except ValueError:
        print("Помилка: введено некоректний код. Спробуйте ще раз.")
if __name__ == "__main__":
    main()
