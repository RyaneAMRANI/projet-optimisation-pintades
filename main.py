from dp import optimize_strategy

def main():
    print("Simulation et optimisation du main démarre\n")
    
    best_ratio, best_profit, history = optimize_strategy()
    
    print(f"\nMeilleure stratégie trouvée sur {len(history)} ans :")
    print(f"Fraction d'œufs gardés pour reproduction : {best_ratio:.2f}")
    print(f"Profit total attendu : {best_profit:.2f} €\n")
    
    headers = [
        "Année", "Adultes M", "Adultes F", "Œufs vendus",
        "Œufs gardés", "Profit annuel", "Surface totale m²",
        "Surface achetée m²", "Cash cumulatif"
    ]
    
    print(" ".join(f"{h:>15}" for h in headers))
    print("-" * 140)
    
    for row in history:
        print(" ".join(
            f"{x:>15.2f}" if isinstance(x, float) else f"{x:>15}"
            for x in row
        ))

if __name__ == "__main__":
    main()


