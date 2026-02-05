import glob

result = []
for file in glob.glob(r"*.txt"):  # Ищем только файлы txt
    # по каждому файлу создадим список содержащий: название, кол-во строк, строки
    with open(file, "r", encoding="utf-8") as f:
        fileinfo = f.readlines()  # Сначала запишем строки
        # Подставим впереди кол-во строк
        fileinfo.insert(0, str(len(fileinfo)) + "\n")
        # Подставим впереди название файла
        fileinfo.insert(0, file + "\n")
        # Добавим в результирующий список
        result.append(fileinfo)
result.sort(
    key=lambda x: x[1], reverse=False
)  # Отсортируем Результирующий Список по кол-ву строк в файлах

with open("result.rtf", "w", encoding="utf-8") as newfile:
    for lines in result:
        newfile.writelines(lines)  # Запишем результирующий список
        newfile.write("\n")  # Перевод строки для следующего файла
