# knn.py
# Completed by: Miles Smith
import csv
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Fish:
    species: str
    weight: float
    length1: float
    length2: float
    length3: float
    height: float
    width: float

# Read a CSV file
# The first column is the fish species
# The second column is the weight of the fish
# The rest of the columns are the length1, length2, length3, height, width
# Created with assistance from GitHub Copilot
def read_fish_CSV(file_path: Path, species: str = "") -> list[Fish]:
    with open(file_path, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        fishes = []
        for row in reader:
            fishes.append(Fish(row[0], float(row[1]), float(row[2]), float(row[3]), float(row[4]), float(row[5]), float(row[6])))
            
        return fishes

def distance(fish1: Fish, fish2: Fish) -> float:
    return ((fish1.length1 - fish2.length1) ** 2
            + (fish1.length2 - fish2.length2) ** 2
            + (fish1.length3 - fish2.length3) ** 2
            + (fish1.height - fish2.height) ** 2
            + (fish1.width - fish2.width) ** 2) ** 0.5


def nearest(k: int, fish: Fish, all_fish: list[Fish]) -> list[Fish]:
    by_distance = sorted(all_fish, key=lambda other: distance(fish, other))
    return by_distance[:k]


def classify(k: int, fish: Fish, all_fish: list[Fish]) -> str:
    neighbors = nearest(k, fish, all_fish)
    counts: dict[str, int] = {}
    for neighbor in neighbors:
        counts[neighbor.species] = counts.get(neighbor.species, 0) + 1
    return max(counts, key=lambda species: counts[species])


def predict(k: int, fish: Fish, all_fish: list[Fish]) -> float:
    neighbors = nearest(k, fish, all_fish)
    return sum(neighbor.weight for neighbor in neighbors) / len(neighbors)


def plot_fish(all_fish: list[Fish]) -> None:
    import matplotlib.pyplot as plt
    species = {}
    for fish in all_fish:
        if fish.species in species:
            species[fish.species].append(fish)
        else:
            species[fish.species] = [fish]
    for key in species:
        plt.scatter([fish.height for fish in species[key]], [fish.width for fish in species[key]], label=key)

    plt.xlabel("Height")
    plt.ylabel("Width")
    plt.legend()
    plt.show()

if __name__ == "__main__":
    p = Path(__file__).with_name('Fish.csv')
    all_fish = read_fish_CSV(p.absolute())
    plot_fish(all_fish)
