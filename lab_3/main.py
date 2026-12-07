

class MyName:
    """Клас для роботи з іменами користувачів"""

    total_names = 0
    email_domain = "itcollege.lviv.ua"

    def __init__(self, name=None):
        if name is None:
            name = "Anonymous"

        if not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        self.name = name.capitalize()

        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        return self.create_email()

    def create_email(self, domain=None) -> str:
        if domain is None:
            domain = MyName.email_domain

        return f"{self.name}@{domain}"

    @property
    def full_name(self) -> str:
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def save_to_file(self, filename="users.txt"):
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        return f"You say: {message}"


# Привітання
print(MyName.say_hello("Привіт! Це моя лабораторна робота!"))

# Створення списку імен
print("\nРозпочинаємо створювати об'єкти!")

names = ("Bohdan", "Marta", "Ilona", None)

# Підрахунок кількості літер та імен
print("Кількість літер у моєму імені:", len("Ilona"))
print("Кількість імен у списку:", len(names))

# Створення об'єктів
all_names = {}

for name in names:
    if name is None:
        user = MyName.anonymous_user()
    else:
        user = MyName(name)

    all_names[name] = user

# Виведення інформації про користувачів
for name, me in all_names.items():
    print("\n" + ">*<" * 20)
    print("Ім'я користувача:", me.name)
    print("ID користувача:", me.my_id)
    print("Інформація:", me.whoami)
    print("Електронна пошта:", me.my_email)
    print("Повна інформація:", me.full_name)
    print("Привітання:", me.say_hello())
    print("Кількість створених об'єктів:", MyName.total_names)
    print("<*>" * 20)

    me.save_to_file()

# Зміна домену електронної пошти
MyName.email_domain = "gmail.com"

print("\nПеревірка зміни домену:")
test_user = MyName("Ilona")
print(test_user.my_email)
print(test_user.create_email("outlook.com"))

# Перевірка правильності імені
print("\nПеревірка імені:")

try:
    wrong_user = MyName("Ilona123")
except ValueError as error:
    print("Помилка:", error)

print("\nРоботу програми завершено!")
print("Загальна кількість створених об'єктів:", MyName.total_names)
print("Дані користувачів збережено у файлі users.txt")
