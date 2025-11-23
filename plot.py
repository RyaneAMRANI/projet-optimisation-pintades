import matplotlib.pyplot as plt
from dp import optimize_strategy

def plot_simulation():
    _, _, history = optimize_strategy()

    years = [row[0] for row in history]
    adults_total = [row[1]+row[2] for row in history]
    eggs_sold = [row[3] for row in history]
    adults_sold = [row[9] for row in history]

    plt.figure(figsize=(10,6))
    plt.plot(years, adults_total, marker='o', label="Adultes total")
    plt.plot(years, eggs_sold, marker='s', label="Œufs vendus")
    plt.plot(years, adults_sold, marker='^', label="Adultes vendus")
    plt.xlabel("Année")
    plt.ylabel("Nombre")
    plt.title("Simulation d'élevage de pintades")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    plot_simulation()
