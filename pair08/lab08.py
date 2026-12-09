#1
# try:
#     a = float(input("a: "))
#     b = float(input("b: "))
# except ValueError:
#     print("введіть числа")
# else:
#     operation = input("операція: ")
#
#     try:
#         if operation == "+":
#             result = a + b
#         elif operation == "-":
#             result = a - b
#         elif operation == "*":
#             result = a * b
#         elif operation == "/":
#             result = a / b
#         else:
#             print("невідома операція")
#     except ZeroDivisionError:
#         print("на нуль ділити не можна")
#     else:
#         if operation in ("+", "-", "*", "/"):
#             print("результат:", result)

#2
# while True:
#     try:
#         grade = int(input("оцінка: "))
#     except ValueError:
#         print("Помилка: потрібно ввести ціле число")
#         continue
#
#     try:
#         if not 1 <= grade <= 12:
#             raise ValueError("Помилка: оцінка повинна бути від 1 до 12")
#     except ValueError as error:
#         print(error)
#     else:
#         print("Прийнято:", grade)
#         break

#3
# students = ["Аня", "Назар", "Іван"]
# grades = {"математика": 11, "інформатика": 12, "історія": 10}
# choice = input("1 - учень, 2 - предмет: ").strip()
#
# if choice == "1":
#     try:
#         index = int(input("індекс: "))
#         print(students[index])
#     except ValueError:
#         print("індекс має бути цілим числом")
#     except IndexError:
#         print("Помилка: учня з таким індексом немає.")
# elif choice == "2":
#     subject = input("предмет: ").strip().lower()
#
#     try:
#         print("оцінка:", grades[subject])
#     except KeyError:
#         print("предмет не знайдено")
# else:
#     print("невідомий пункт меню")

#4
from operator import itemgetter
from pathlib import Path


folder = Path(__file__).resolve().parent
records = []
skipped = 0

try:
    with (folder / "students.txt").open(encoding="utf-8-sig") as file:
        for number, line in enumerate(file, 1):
            fields = line.strip().split(";")

            try:
                if len(fields) != 2 or not fields[0].strip():
                    raise ValueError("неправильний формат")
                name = fields[0].strip()

                try:
                    score = int(fields[1])
                except ValueError:
                    raise ValueError("бал має бути цілим числом") from None

                if not 0 <= score <= 100:
                    raise ValueError("бал має бути від 0 до 100")
            except ValueError as error:
                print(f"рядок {number} пропущено: {error}")
                skipped += 1
            else:
                records.append((name, score))
except FileNotFoundError:
    print("файл students.txt не знайдено")
except (OSError, UnicodeError):
    print("не вдалося прочитати students.txt")
else:
    records.sort(key=itemgetter(1), reverse=True)

    try:
        with (folder / "report.txt").open("w", encoding="utf-8") as file:
            for name, score in records:
                file.write(f"{name};{score}\n")
    except OSError:
        print("не вдалося записати report.txt")
    else:
        print("правильних записів:", len(records))
        print("пропущено:", skipped)
        print("створено report.txt")
