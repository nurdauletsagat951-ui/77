from datetime import datetime
import os

# Файл атауы
LOG_FILE = "log.txt"

# 1-бөлім және Қосымша талаптар: Мәліметтерді енгізу және тексеру
print("--- Қолданушы мәліметтерін енгізу ---")

# Атты тексеру (бос болмауы керек)
while True:
    name = input("Атыңыз: ").strip()
    if name:
        break
    print("Қате: Атыңыз бос болмауы керек! Қайта енгізіңіз.")

# Жасты тексеру (тек оң сан болуы керек)
while True:
    age_input = input("Жасыңыз: ").strip()
    if age_input.isdigit():  # Тек сан ба екенін тексереді
        age = int(age_input)
        if age >= 0:
            break
        else:
            print("Қате: Жас теріс мән қабылдамайды!")
    else:
        print("Қате: Жас тек сан болуы керек!")

# Қаланы енгізу
city = input("Қалаңыз: ").strip()
if not city:
    city = "Көрсетілмеген"

# Енгізілген мәліметтерді экранға шығару
print("\n--- Енгізілген мәліметтер ---")
print(f"Аты: {name}\nЖасы: {age}\nҚаласы: {city}\n")


# 2-бөлім: Әрекеттерді журналға жазу (Лог жүйесі)
# Қазіргі уақытты алу
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Жазба форматы
log_entry = f"[{current_time}] Пайдаланушы тіркелді | Аты: {name} | Жасы: {age} | Қаласы: {city}\n"

# Файлдың соңына жаңа жазбаны қосу ('a' режимі бұрынғы жазбаларды өшірмейді)
with open(LOG_FILE, "a", encoding="utf-8") as file:
    file.write(log_entry)


# 3-бөлім: Журнал статистикасы
print("===== Статистика =====")

if os.path.exists(LOG_FILE):
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()
    
    # Жалпы тіркелген пайдаланушылар саны (файлдың жолдар саны)
    user_count = len(lines)
    
    if user_count > 0:
        # Соңғы жазбаны алу
        last_entry = lines[-1].strip()
        
        # Соңғы жазбадан ақпаратты бөліп алу (парсинг)
        # Формат: [уақыт] Пайдаланушы тіркелді | Аты: X | Жасы: Y | Қаласы: Z
        parts = last_entry.split(" | ")
        
        # Уақытты алу (жақшаларды алып тастау)
        last_time = parts[0].split("]")[0].replace("[", "")
        
        # Соңғы пайдаланушының атын алу
        last_name = parts[1].replace("Аты: ", "")
        
        print(f"Тіркелген пайдаланушылар саны: {user_count}")
        print(f"Соңғы пайдаланушы: Аты: {last_name}")
        print(f"Соңғы әрекет: {last_time}")
    else:
        print("Журнал бос.")
else:
    print("Тіркелгілер журналы әлі жасалмаған (Лог файл табылмады).")