from storage import save_data, load_data

DATA_FILE = "bestiary.json"


def add_monster(monsters, name, threat):
    monsters.append({"name": name, "threat": threat})
    return monsters


def show_monsters(monsters):
    if not monsters:
        print("No monsters logged yet.")
        return
    for monster in monsters:
        print(f"{monster['name']} has a threat level of {monster['threat']}/100")


def main():
    monsters = load_data(DATA_FILE)

    print("Current bestiary:")
    show_monsters(monsters)

    name = input("\nNew monster name: ")
    threat = int(input("Threat level: "))

    monsters = add_monster(monsters, name, threat)
    save_data(DATA_FILE, monsters)

    print("\nLogged! Updated bestiary:")
    show_monsters(monsters)


if __name__ == "__main__":
    main()
