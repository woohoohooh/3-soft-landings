for i in range(1, 10000):
    filename = f"{i:04d}.html"

    with open(filename, "w", encoding="utf-8"):
        pass

print("Создано 9999 пустых HTML-файлов: от 0001.html до 9999.html")