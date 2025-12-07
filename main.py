# main.py

# Імпортуємо всі необхідні класи
from CsvReader import CsvReader
from CsvToJsonConverter import CsvToJsonConverter
from JsonReader import JsonReader
from StudentFinder import StudentFinder

def main():
    """
    Основна функція для виконання всіх завдань лабораторної роботи.
    """
    # 1. Загальні змінні для URL та шляху до файлу
    csv_url = "https://informer.com.ua/dut/python/import/st_gt.csv"
    json_path = "students_data.json"

    print("=========================================")
    print("🚀 Старт лабораторної роботи з обробки даних")
    print("=========================================")
    
    # --- Крок 1: Тест CsvReader ---
    print("\n--- 1. Тест CsvReader (Читання даних з CSV URL) ---")
    try:
        csv_reader = CsvReader()
        data_from_csv = csv_reader.read_data(csv_url)
        print(f"✅ Успішно прочитано {len(data_from_csv)} рядків з CSV.")
        if data_from_csv:
            print("Перші два рядки:")
            for row in data_from_csv[:2]:
                print(f"   {row}")
    except Exception as e:
        print(f"❌ Помилка при читанні CSV: {e}")
        return # Зупиняємо виконання, якщо не вдалося прочитати CSV

    # --- Крок 2: Конвертація CSV до JSON ---
    print("\n--- 2. Конвертація CSV -> JSON ---")
    try:
        converter = CsvToJsonConverter()
        converter.read_and_convert(csv_url, json_path)
        print(f"✅ Дані конвертовано та збережено у файл: {json_path}")
    except Exception as e:
        print(f"❌ Помилка при конвертації CSV -> JSON: {e}")
        return # Зупиняємо виконання, якщо не вдалося конвертувати

    # --- Крок 3: Читання та відображення даних з JSON ---
    print("\n--- 3. Тест JsonReader (Читання даних з JSON) ---")
    try:
        json_reader = JsonReader()
        # json_reader.display_data(json_path) # Цей метод виводить всі дані (закоментовано для чистоти)
        print("✅ JsonReader готовий. (Весь масив даних не відображається)")
    except Exception as e:
        print(f"❌ Помилка при ініціалізації JsonReader: {e}")
        return

    # --- Крок 4: Пошук та виведення інформації про студентів ---
    print("\n--- 4. Тест StudentFinder (Пошук) ---")
    try:
        finder = StudentFinder(json_reader)
        finder.load_data(json_path)
        
        surname_to_find = "Барченко"
        print(f"🔎 Пошук студентів за прізвищем: **{surname_to_find}**")
        
        found_students = finder.find_students_by_surname(surname_to_find)
        finder.display_students_info(found_students)
    except Exception as e:
        print(f"❌ Помилка при роботі StudentFinder: {e}")

    print("\n=========================================")
    print("✅ Лабораторну роботу завершено.")
    print("=========================================")


if __name__ == "__main__":
    # Весь код виконання обгорнуто у функцію main(), яка викликається тут.
    # Це є стандартною та рекомендованою практикою у Python.
    main()