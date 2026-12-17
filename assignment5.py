import json
from math import ceil

def parse_line(line):
    cleaned = line.rstrip("\r\n")
    parts = cleaned.split(",")
    if len(parts) != 2:
        raise ValueError("exspected 2 values")

    colour = parts[0].strip().lower()
    litr_str = parts[1].strip()
    if not litr_str.isdigit():
        raise ValueError("litres must be a whole number")
    litr = int(litr_str)
    if litr < 1 or litr > 100:
        raise ValueError("litres must be from 1 to 100")
    new_entry = (colour, litr)
    return new_entry

def vans_needed(litres):
    return ceil(litres / 30)

def load_totals(filename):
    try:
        with open(filename, "r") as file:
            total_map = json.load(file)
    except FileNotFoundError:
        return{}
    return total_map
totals = load_totals("totals.json")
lines = []
found = True
try:
    with open("today.csv", "r") as file:
        file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File toda.csv not found")
    found = False
if found:
    accepted = 0
    rejected = 0
    today_litres = 0
    errors = []
    line_number = 1
    for line in lines:
        line_number += 1
        if line.stript() == "":
            continue
        try:
            colour, litres = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")
        else:
            totals[colour] = totals.get(colour, 0) + litres
            today_litres += litres
            accepted += 1

    with open("errors.txt", "w") as err_file:
        for err in errors:
            err_file.write(err + "\n")

    with open("totals.json", "w") as totals_file:
        json.dump(totals, totals_file, indent=2)

    with open("history.txt", "a") as hist_file:
        hist_file.write(f"{accepted} accepted, {rejected} rejected, {today_litres} litres\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Litres today: {today_litres}")
    print(f"Vans needed: {vans_needed(today_litres)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for colour, total in totals.items():
            print(f"  {colour}: {total}")

        top_colour = None
        top_litres = -1
        for colour, total in totals.items():
            if total > top_litres:
                top_litres = total
                top_colour = colour

        print(f"Top colour: {top_colour} ({top_litres} litres)")
