import random

print("\n Remember the following: \n R for Rock \n P for Paper \n S for Scissors")

def main():
    
    player_score = 0
    opponent_score = 0
    
    choice_map = {'R': 'Rock', 'P': 'Paper', 'S': 'Scissors'}
    choices = list(choice_map.keys()) 
    
    while True:
        print(f"Score: Player {player_score} - Opponent {opponent_score}")

        player_choice = input("Choose Rock, Paper, or Scissors: ").upper()
        
        if player_choice not in choices:
            print("Invalid choice. Please try again.")
            continue

        opponent_choice = random.choice(choices)
        
        print(f"\nYour choice: {choice_map[player_choice]}")
        print(f"Opponent's choice: {choice_map[opponent_choice]}")
        
        if player_choice == opponent_choice:
            print("\nIt's a TIE!")
        elif (player_choice == 'R' and opponent_choice == 'S') or \
             (player_choice == 'P' and opponent_choice == 'R') or \
             (player_choice == 'S' and opponent_choice == 'P'):
            print("\nYou WIN this round!")
            player_score += 1 
        else:
            print("\nYou LOSE this round!")
            opponent_score += 1 
            
        play_again = input("\nPlay again? (Y/N): ").upper()
        if play_again != 'Y':
            break 
    print("-----------------------")        
    print("      Final Score")
    print(f"   Player: {player_score} | Opponent: {opponent_score}")
    print("-----------------------") 
    print("\nThanks for playing!")

main()