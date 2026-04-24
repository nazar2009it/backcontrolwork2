layout = {
    'q':'й','w':'ц','e':'у','r':'к','t':'е','y':'н','u':'г','i':'ш','o':'щ','p':'з',
    'a':'ф','s':'ы','d':'в','f':'а','g':'п','h':'р','j':'о','k':'л','l':'д',
    'z':'я','x':'ч','c':'с','v':'м','b':'и','n':'т','m':'ь'
}

# создаём обратный словарь ПРОСТО
reverse_layout = {}

for key in layout:
    reverse_layout[layout[key]] = key


while True:
    word = input("Введите слово (для выхода 'q'): ").lower()

    if word == 'q':
        print("программа завершена")
        break

    result = ""

    for char in word:
        if char in layout:
            result = result + layout[char]
        elif char in reverse_layout:
            result = result + reverse_layout[char]
        else:
            result = result + char

    print(result)



