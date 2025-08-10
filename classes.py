import random

class Question:
    """Varje instans representerar en quiz-fråga med svarsalternativ"""
    def __init__(self, text, category, options, correct_answer):
        self.text = text
        self.category = category
        self.options = options
        self.correct_answer = correct_answer
    
    def display(self):
        """Skriver ut frågan med svarsalternativ"""
        print(f"\nKategori: {self.category}")
        print(f"\nFråga: {self.text}")
        for key, value in self.options.items():
            print(f"{key}: {value}")

    def is_correct_answer(self, player_answer):
        """Kontrollerar om spelarens svar är korrekt"""
        return player_answer.upper() == self.correct_answer
  
# ====================================================================== #
class Player:
    """Varje instans representerar en spelare"""
    def __init__(self, name):
        self.name = name
        self.score = 0

    # Returnerar spelarens namn som en sträng
    def __str__(self):
        return self.name
    
    def get_info(self):
        return f"{self.name} ({self.score} poäng)"
    
    def get_score(self):
        return self.score

# ====================================================================== #
class GameManager:
    """Varje instans representerar ett spel (bestående av en eller flera spelomgångar)"""
    def __init__(self, players=None, questions=None): # `None` gör det möjligt att skapa en instans utan att direkt behöva ange spelare och frågor
        self.players = players
        self.questions = questions

    def play_game(self):
        """Huvudmetod för att spela spelet"""
        
        print("\n— Spela frågesport —\n")

        # Skapa spelare
        self.set_players()

       # Slumpa turordningen
        self.shuffle_players()
        
        # Välj spelläge (bestämt antal omgångar eller oändligt spel)
        game_mode = self.set_game_mode()
        if game_mode == 1:
            num_rounds = self.set_num_rounds(game_mode)
        else:
            num_rounds = None
        
        round_counter = 0

        # while True-loopen hanterar en spelomgång
        while True:
            # Kontrollera om spelet ska avslutas
            if self.should_end_game(round_counter, num_rounds):
                self.end_game()
                break
            
            # Visa meddelande i början av varje spelomgång
            print(f"\nOmgång {round_counter + 1}")

            # Hantera varje spelares tur
            for player in self.players:
                self.handle_player_turn(player)
            
            # Visa poängställningen efter varje spelrunda
            self.show_leaderboard()
            round_counter += 1

            # Ge användaren möjlighet att avsluta spelet efter varje avslutad runda
            answer = input("\nTryck ENTER för att gå vidare till nästa runda.\nTryck X för att avsluta spelet.").strip().upper()
            if answer == "X":
                self.end_game()
                break
            else:
                pass

    def set_players(self):
        """Låter användaren skapa ett valfritt antal spelare"""
        while True:
            try:
                # Låt användaren ange antal spelare 
                num_players = int(input("Ange antal spelare: "))
                if num_players > 0: # Loopen avslutas när inmatningen är giltig
                    break
                else:
                    print("Det måste finnas minst en spelare.")
            except ValueError:
                print("Felaktig inmatning, ange ett heltal.")
        
        for i in range(num_players):
            # Låt användaren mata in varje spelare
            name = input(f"Ange namn för spelare {i + 1}: ")
            self.players.append(Player(name))

    def shuffle_players(self):
        """Slumpar turordningen för spelarna"""
        random.shuffle(self.players)
        print('\nTurordningen har slumpats:')
        for player in self.players:
            print(player)

    def sort_players_by_score(self):
        """Sortera spelarna efter antal poäng i fallande ordning"""
        sorted_players = sorted(self.players, key=Player.get_score, reverse=True)
        return sorted_players

    def set_game_mode(self):
        """Låter användaren välja spelläge"""
        print('\nVälj spelläge:')
        print('1. "Bäst av X omgångar": Spelaren med flest poäng efter X omgångar vinner spelet.')
        print('2. "Evighetsspel": Spelet fortsätter tills du väljer att avbryta det, eller när frågorna tar slut.')

        while True:
            try:
                # Låt användaren välja spelläge
                game_mode = int(input('Välj spelläge genom att ange en siffra: '))
                if game_mode in [1, 2]:
                    return game_mode # Loopen bryts när användaren anger giltig inmatning
                else:
                    print('Felaktig inmatning, försök igen.')
            except ValueError:
                print('Felaktig inamtning, ange ett heltal.')

    def set_num_rounds(self, game_mode):
        """Låter användaren välja antal spelomgångar"""
        if game_mode == 1:
            while True:
                try:
                    num_rounds = int(input("Ange antal omgångar: "))
                    if num_rounds > 0: # Loopen bryts när användaren anger giltig inmatning
                        return num_rounds
                    else:
                        print('Spelet måste bestå av minst en omgång. Ange ett heltal större än 0.')
                except ValueError:
                    print('Felaktig inmating, ange ett heltal.')
        elif game_mode == 2:
            pass
                   
    def should_end_game(self, round_counter, num_rounds):
        """Kontrollerar om spelet ska avslutas"""
        if not self.questions: # Om listan med frågor är tom
            print('\nDet finns inga frågor kvar.\n')
            return True

        # Kontrollera om ett förbestämt antal omgångar har spelats
        if num_rounds is not None and round_counter == num_rounds:
            # "is not None" kontrollerar att det inte är ett evighetsspel
            # Jämför man en `int` (round_counter) med "None" (num_rounds i ett evighetsspel) får man ett TypeError
            # Vi undviker detta genom att använda "is not None"
            return True

        return False
    
    def end_game(self):
        """Utser en vinnare och visar poängställningen."""

        # Sorterar listan med spelare efter antal poäng
        sorted_players = self.sort_players_by_score()
        
        # Vinnaren har index 0 i den sorterade listan
        winner = sorted_players[0]
        print("\nDet var den sista frågan! Spelet är slut.")
        print(f'\n{winner} har vunnit spelet!')
        print("\nSpelet avslutas.")
        
    def handle_player_turn(self, player):
        """Hanterar frågeställningen till varje spelare i turordning"""
        print(f"\n{player}, det är din tur!")

        # Ge en slumpmässig fråga till spelaren
        question = random.choice(self.questions)

        # Ta bort frågan från listan (för att undvika upprepning av frågor)
        self.questions.remove(question) 
       
        # Visa frågan
        question.display() 

        # Ta emot spelarens svar
        player_answer = self.get_player_answer()

        # Kontrollera om spelaren har svarat rätt och uppdatera poängen
        if question.is_correct_answer(player_answer):
            print(f"Rätt svar! 1 poäng till {player}")
            player.score += 1
        else:
            self.show_correct_answer(question)

    def get_player_answer(self):
        """Tar emot och validerar spelarens svar"""
        player_answer = input("\nAnge ditt svar (A, B, C eller D): ").strip().upper()
        while player_answer not in ["A", "B", "C", "D"]:
            player_answer = input("Felaktig inmatning. Ange bokstaven framför det svarsalternativ du vill välja: ").strip().upper()
        return player_answer

    def show_correct_answer(self, question):
        """Visar det rätta svaret om spelaren svarar fel"""
        correct_key = question.correct_answer # Variabel för bokstaven framför det rätta svaret (t. ex "A")
        correct_value = question.options[correct_key] # Variabel för det rätta svaret (t. ex. "Stockholm")
        print(f'\nFel svar! Det rätta svaret var "{correct_key}: {correct_value}".')

    def show_leaderboard(self):
        print("\nLEDARTAVLA\n")

        sorted_players = self.sort_players_by_score()
        
        # Numrera (enumerate) spelarna efter placering och skriv ut
        for index, player in enumerate(sorted_players, start=1):
            print(f'{index}. {player.get_info()}')

# ====================================================================== #
