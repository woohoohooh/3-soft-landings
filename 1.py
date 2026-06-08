for i in range(1, 10000):
    filename = f"{i:04d}.html"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title></title>
</head>
<body>

</body>
</html>
""")

print("Готово! Создано 9999 HTML-файлов.")