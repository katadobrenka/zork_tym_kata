# prospeepodat studium na vscht: dat si pivo v carbonu, udelat laborky OACH, kariérní poradna, ziskat potvrzeni o studiu

from __future__ import annotations

from dataclasses import dataclass, field

EAST = "east"
WEST = "west"
NORTH = "north"
SOUTH = "south"

OPPOSITE = {"east": "west", "west": "east", "north": "south", "south": "north"}


@dataclass
class Room:
    name: str
    popis: str
    exits: dict[str, Room] = field(default_factory=dict)


pkc = Room(name="PKC", popis="Místo, kde lze najít pomocnou ruku")
respirium = Room(name="Respirium", popis="Místo k odpočinku i studování")
ia_kancl = Room(name="IAESTE kancelář", popis="Místo chaosu a přátelské atmosféry")
carbon = Room(name="Carbon", popis="Místo zábavy a veselí")
lab = Room(name="Laboratoř anorganické chemie", popis="Chemická laboratoř")
dekanat = Room(
    name="Děkanát",
    popis="Místo, kde se dá vyřešit spoustu problémů souvisejících se studiem",
)


def connect(start: Room, dir: str, end: Room):
    start.exits[dir] = end
    end.exits[OPPOSITE[dir]] = start


connect(respirium, EAST, ia_kancl)
connect(ia_kancl, NORTH, pkc)

current_room = respirium

while True:
    print(f"Jsi v místnosti: {current_room.name}")
    print(current_room.popis)
    vychody = current_room.exits.keys()
    print(f"Můžeš se pohybovat do těchto směrů: {", ".join(vychody)}")
    radek = input()

    radek = radek.strip().lower()
    mozny_prikaz = radek.split()

    if len(mozny_prikaz) != 2:
        print("Špatně, zkus to znovu!")
        continue

    prikaz, hodnota = mozny_prikaz

    if prikaz == "go":

        if hodnota in vychody:
            current_room = current_room.exits[hodnota]
        else:
            print("Musíš napsat validní směr!")
            continue
    else:
        print("Zadej validní příkaz!")
        continue
