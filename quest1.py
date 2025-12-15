from pymongo import MongoClient
from pymongo.errors import PyMongoError
from bson.objectid import ObjectId

# Використовую підключення через докер, бо з атласом безплатним не вийшло
uri = "mongodb://localhost:27017/"

client = MongoClient(uri)

# Перевірка з'єднання
try:
    client.admin.command('ping')
    print("Успішно підключено до локального Docker")
except Exception as e:
    print(f"Помилка підключення: {e}")
    exit()

db = client["cat_database"]
collection = db["cats"]

# --- ФУНКЦІЇ CRUD ---

def create_cat(name, age, features):
    try:
        document = {
            "name": name,
            "age": age,
            "features": features
        }
        result = collection.insert_one(document)
        print(f"Кота успішно додано з _id: {result.inserted_id}")
    except PyMongoError as e:
        print(f"Помилка при вставці даних: {e}")

def get_all_cats():
    try:
        cats = collection.find()
        print("\n--- Список всіх котів ---")
        count = 0
        for cat in cats:
            print(cat)
            count += 1
        if count == 0:
            print("Колекція порожня.")
        print("-------------------------")
    except PyMongoError as e:
        print(f"Помилка при отриманні даних: {e}")

def get_cat_by_name(name):
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(f"\nЗнайдено кота: {cat}")
        else:
            print(f"\nКота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при пошуку: {e}")

def update_cat_age(name, new_age):
    try:
        result = collection.update_one(
            {"name": name},
            {"$set": {"age": int(new_age)}}
        )
        if result.matched_count > 0:
            print(f"Вік кота '{name}' успішно оновлено.")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при оновленні: {e}")

def add_feature_to_cat(name, feature):
    try:
        result = collection.update_one(
            {"name": name},
            {"$push": {"features": feature}}
        )
        if result.matched_count > 0:
            print(f"Характеристику '{feature}' додано до кота '{name}'.")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при оновленні: {e}")

def delete_cat_by_name(name):
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count > 0:
            print(f"Кота '{name}' видалено.")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при видаленні: {e}")

def delete_all_cats():
    try:
        result = collection.delete_many({})
        print(f"Видалено записів: {result.deleted_count}")
    except PyMongoError as e:
        print(f"Помилка при видаленні: {e}")

# --- ГОЛОВНЕ МЕНЮ ---
def main():
    while True:
        print("\n--- Керування базою котів (Docker Local) ---")
        print("1. Додати кота")
        print("2. Показати всіх")
        print("3. Знайти за ім'ям")
        print("4. Оновити вік")
        print("5. Додати характеристику")
        print("6. Видалити кота")
        print("7. Видалити всіх")
        print("8. Вихід")
        
        choice = input("Оберіть дію: ")

        if choice == '1':
            name = input("Ім'я кота: ")
            try:
                age = int(input("Вік кота: "))
            except ValueError:
                print("Вік має бути числом!")
                continue
            feats = input("Характеристики (через кому): ").split(',')
            features = [f.strip() for f in feats if f.strip()]
            create_cat(name, age, features)

        elif choice == '2':
            get_all_cats()

        elif choice == '3':
            name = input("Введіть ім'я для пошуку: ")
            get_cat_by_name(name)

        elif choice == '4':
            name = input("Введіть ім'я кота: ")
            age = input("Введіть новий вік: ")
            update_cat_age(name, age)

        elif choice == '5':
            name = input("Введіть ім'я кота: ")
            feature = input("Введіть нову характеристику: ")
            add_feature_to_cat(name, feature)

        elif choice == '6':
            name = input("Введіть ім'я кота для видалення: ")
            delete_cat_by_name(name)

        elif choice == '7':
            confirm = input("Ви впевнені? (y/n): ")
            if confirm.lower() == 'y':
                delete_all_cats()

        elif choice == '8':
            print("Роботу завершено.")
            break
        else:
            print("Невірний вибір.")

if __name__ == "__main__":
    # Створення тестового кота, якщо база порожня
    try:
        if collection.count_documents({}) == 0:
            create_cat("barsik", 3, ["ходить в капці", "дає себе гладити", "рудий"])
    except:
        pass
    
    main()