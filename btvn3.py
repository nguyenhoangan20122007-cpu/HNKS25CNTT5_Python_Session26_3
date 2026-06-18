from abc import ABC, abstractmethod
from tabulate import tabulate

class Champion(ABC):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp
        self.base_atk = base_atk
    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return round(self.base_hp + self.calculate_skill_damage() * 1.5, 2)

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() == other.get_combat_power()
        return NotImplemented

    def __str__(self):
        return (f"{self.champion_id} - {self.name} "
                f"({self.__class__.__name__}) | "
                f"Power: {self.get_combat_power()}")


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.ability_power
    
def display(champ_list):
    table = []
    for champ in champ_list:
        power = champ.get_combat_power()
        champ_class = champ.__class__.__name__
        if isinstance(champ, Warrior):
            unique_stat = f"Armor: {champ.shield_bonus}"
        else:
            unique_stat = f"Mana: {champ.ability_power}"
        row = [
            champ.champion_id,
            champ.name,
            champ_class,
            champ.base_hp,
            champ.base_atk,
            unique_stat,
            power
        ]
        table.append(row)

    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(tabulate(
        table,
        headers=[
            "Mã",
            "Tên tướng",
            "Hệ",
            "HP",
            "ATK",
            "Chỉ số riêng",
            "Chiến lực"
        ],
        tablefmt="github"
    ))

def find_index(champion_id, champ_list):
    for index, champ in enumerate(champ_list):
        if champ.champion_id == champion_id:
            return index
    return -1

def add_champ(champ_list):
    print("\n--- TẠO TƯỚNG ---")
    champion_id = input("Nhập mã tướng: ").strip().upper()
    if find_index(champion_id, champ_list) != -1:
        print("Mã tướng đã tồn tại!")
        return
    name = input("Nhập tên tướng: ").strip().title()
    choice = input("Chọn hệ (1-Warrior, 2-Mage): ").strip()
    if choice == "1":
        champion_class = Warrior
        unique_name = "Armor"
    elif choice == "2":
        champion_class = Mage
        unique_name = "Mana"
    else:
        print("Lựa chọn không hợp lệ!")
        return
    try:
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))
        unique_value = int(input(f"Nhập {unique_name}: "))
    except ValueError:
        print("Vui lòng nhập số nguyên!")
        return
    new_champion = champion_class(
        champion_id,
        name,
        hp,
        atk,
        unique_value
    )
    champ_list.append(new_champion)
    print("\nThêm tướng thành công!")
    print(new_champion)

def compare_champ(champ_list):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()
    index1 = find_index(id1, champ_list)
    index2 = find_index(id2, champ_list)
    if index1 == -1 or index2 == -1:
        print("Mã tướng không tồn tại!")
        return
    champ1 = champ_list[index1]
    champ2 = champ_list[index2]
    print("\nThông tin so sánh:")
    print(champ1)
    print(champ2)
    if champ1 > champ2:
        print(f"\nKết quả: {champ1.name} mạnh hơn {champ2.name}.")
    elif champ2 > champ1:
        print(f"\nKết quả: {champ2.name} mạnh hơn {champ1.name}.")
    else:
        print("\nHai tướng có sức mạnh ngang nhau.")


def calculate_power(champ_list):
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")
    ids = input("Nhập danh sách mã tướng (cách nhau bởi dấu phẩy): ").upper().split(",")
    total_power = 0
    print("\nDanh sách đội hình:")
    for i, champion_id in enumerate(ids, start=1):
        champion_id = champion_id.strip()
        index = find_index(champion_id, champ_list)
        if index == -1:
            print(f"{i}. {champion_id} : Không tồn tại")
            continue
        champ = champ_list[index]
        print(f"{i}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power()}")
        total_power = champ + total_power
    print(f"\nTổng chiến lực đội hình: {total_power}")


def main():
    champion_pool = [
        Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        Mage("MAG01", "Rikkei Wizard", 800, 500, 250)
    ]
    while True:
        print("""
============ MENU ============
1. Hiển thị bể tướng
2. Thêm quân cờ mới
3. So sánh 2 quân cờ
4. Tính tổng chiến lực đội hình
5. Thoát
==============================
""")

        choice = input("Mời bạn nhập lựa chọn: ").strip()
        if not choice.isdigit():
            print("Vui lòng nhập số!")
            continue
        choice = int(choice)
        match choice:
            case 1:display(champion_pool)
            case 2:add_champ(champion_pool)
            case 3:compare_champ(champion_pool)
            case 4:calculate_power(champion_pool)
            case 5:
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto Battler Manager!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()