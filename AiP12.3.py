def dictionary():
    with open('en-ru.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()

    ru_en = {}

    for line in lines:
        if '-' in line:
            en, ru = line.split('-', 1)
            en_word = en.strip()
            ru_words = [word.strip() for word in ru.strip().split(',')]

            for ru_word in ru_words:
                if ru_word in ru_en:
                    if en_word not in ru_en[ru_word]:
                        ru_en[ru_word].append(en_word)
                else:
                    ru_en[ru_word] = [en_word]

    with open('ru-en.txt', 'w', encoding='utf-8') as file:
        for ru_word in sorted(ru_en.keys()):
            en_words = sorted(ru_en[ru_word])
            file.write(f"{ru_word} - {', '.join(en_words)}\n")

dictionary()