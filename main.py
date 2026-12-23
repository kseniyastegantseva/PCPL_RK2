"""Запросы к данным о компьютерах и жёстких дисках из РК1."""

from dataclasses import dataclass


@dataclass
class HardDrive:
    id: int
    model: str
    capacity_gb: int
    computer_id: int


@dataclass
class Computer:
    id: int
    name: str


@dataclass
class ComputerHardDrive:
    computer_id: int
    hard_drive_id: int


computers = [Computer(1, "Астра Workstation"), Computer(2, "Архивный сервер"),
             Computer(3, "Бета Tower"), Computer(4, "Гамма Mini")]
hard_drives = [HardDrive(101, "NVMe Samsung 990 Pro", 2000, 1),
               HardDrive(102, "SATA Seagate Barracuda", 1000, 1),
               HardDrive(103, "HDD WD Gold", 4000, 2),
               HardDrive(104, "SSD Kingston KC3000", 512, 3),
               HardDrive(105, "USB WD Elements", 8000, 2)]
computers_hard_drives = [ComputerHardDrive(1, 101), ComputerHardDrive(1, 102),
                         ComputerHardDrive(2, 103), ComputerHardDrive(2, 105),
                         ComputerHardDrive(3, 104), ComputerHardDrive(3, 105)]


def query_g1(computers, hard_drives):
    """Компьютеры на «А» с дисками: имя и список пар (модель, объём)."""
    result = []
    for computer in computers:
        if computer.name.casefold().startswith("а"):
            drives = [(d.model, d.capacity_gb) for d in hard_drives
                      if d.computer_id == computer.id]
            if drives:
                result.append((computer.name, drives))
    return result


def query_g2(computers, hard_drives):
    """Максимальный объём диска каждого компьютера по убыванию."""
    result = []
    for computer in computers:
        capacities = [d.capacity_gb for d in hard_drives if d.computer_id == computer.id]
        if capacities:
            result.append((computer.name, max(capacities)))
    return sorted(result, key=lambda row: row[1], reverse=True)


def query_g3(computers, hard_drives, links):
    """Пары многие-ко-многим, отсортированные по имени компьютера."""
    result = [(c.name, d.model, d.capacity_gb)
              for c in computers for link in links for d in hard_drives
              if c.id == link.computer_id and d.id == link.hard_drive_id]
    return sorted(result, key=lambda row: row[0].casefold())


def main():
    print("Запрос Г1")
    result = query_g1(computers, hard_drives)
    for name, drives in result:
        print(f"{name}:")
        for model, capacity in drives:
            print(f"  - {model}, {capacity} ГБ")
    if not result:
        print("Компьютеров на «А» с жёсткими дисками нет.")

    print("\nЗапрос Г2")
    result = query_g2(computers, hard_drives)
    for name, capacity in result:
        print(f"{name}: {capacity} ГБ")
    if not result:
        print("Нет компьютеров с жёсткими дисками.")

    print("\nЗапрос Г3")
    result = query_g3(computers, hard_drives, computers_hard_drives)
    for name, model, capacity in result:
        print(f"{name} — {model}, {capacity} ГБ")
    if not result:
        print("Связанных пар компьютеров и жёстких дисков нет.")


if __name__ == "__main__":
    main()
