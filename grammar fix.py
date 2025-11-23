import phunspell
import pandas as pd

# Русский словарь
pspell = phunspell.Phunspell('ru_RU')

# Проверка текста
text = "Привет, это проверка орфографии"
words = text.split(' ')

df = pd.read_excel('types.xlsx')
texts_to_check = df.iloc[:, 0].tolist()


for text in texts_to_check[:10]:
    words = text.split(' ')
    print(text)

    for i in range(len(words)):
        if words[i][-1] in [',','.',':']:
            words[i] = words[i][:-1]
        print(f"\t{words[i]}")
        if not pspell.lookup(words[i]):
            print(f"\t\tОшибка: {words[i]}")
            print(f"\t\tВарианты: {pspell.suggest(words[i])}")
