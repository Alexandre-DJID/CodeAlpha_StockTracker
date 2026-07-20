def suivre_portfolio():

    prix_actions = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "GOOGL": 140.0,
        "MSFT": 330.0,
        "AMZN": 130.0
    }
    
    print("=== Tracker de Portfolio Boursier ===")
    print("Actions disponibles dans la base :", ", ".join(prix_actions.keys()))
    
    investissement_total = 0.0
    portfolio = {}
    
    
    while True:
        action = input("\nEntrez le symbole de l'action (ou 'fin' pour terminer) : ").upper()
        
        if action == 'FIN':
            break
            
        if action not in prix_actions:
            print("Erreur : Cette action n'est pas reconnue dans notre système.")
            continue
            
        try:
            
            quantite = int(input(f"Combien d'actions {action} possédez-vous ? "))
            if quantite < 0:
                print("Erreur : La quantité ne peut pas être négative.")
                continue
        except ValueError:
            print("Erreur : Veuillez entrer un nombre entier valide.")
            continue
            
        
        portfolio[action] = quantite
        valeur_ligne = quantite * prix_actions[action]
        investissement_total += valeur_ligne
        print(f"-> {quantite}x {action} ajouté(s). Valeur de cette ligne : {valeur_ligne}$")
        
    
    print("\n--- Résumé du Portfolio ---")
    if not portfolio:
        print("Aucune action n'a été saisie.")
    else:
        for act, qte in portfolio.items():
            print(f"{act} : {qte} actions à {prix_actions[act]}$ = {qte * prix_actions[act]}$")
            
    print(f"\nValeur totale de l'investissement : {investissement_total}$")


if __name__ == "__main__":
    suivre_portfolio()