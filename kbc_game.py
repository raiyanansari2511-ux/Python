"""
Two-Player KBC (Kaun Banega Crorepati) Game
Console-based multiple choice quiz game
"""

import random

# Question Bank with difficulty levels
QUESTIONS = [
    # Easy Questions (Prize: ₹1,000 - ₹10,000)
    {
        "level": 1,
        "prize": 1000,
        "question": "What is the capital of India?",
        "options": ["A) Mumbai", "B) Delhi", "C) Bangalore", "D) Chennai"],
        "correct_answer": "B",
    },
    {
        "level": 2,
        "prize": 2000,
        "question": "How many colors are there in the Indian flag?",
        "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
        "correct_answer": "B",
    },
    {
        "level": 3,
        "prize": 5000,
        "question": "What is the largest planet in our solar system?",
        "options": ["A) Saturn", "B) Mars", "C) Jupiter", "D) Neptune"],
        "correct_answer": "C",
    },
    {
        "level": 4,
        "prize": 10000,
        "question": "Who wrote the Indian Constitution?",
        "options": ["A) Jawaharlal Nehru", "B) Dr. B.R. Ambedkar", "C) Mahatma Gandhi", "D) Sardar Patel"],
        "correct_answer": "B",
    },
    # Medium Questions (Prize: ₹20,000 - ₹100,000)
    {
        "level": 5,
        "prize": 20000,
        "question": "What is the chemical symbol for Gold?",
        "options": ["A) Go", "B) Gd", "C) Au", "D) Ag"],
        "correct_answer": "C",
    },
    {
        "level": 6,
        "prize": 40000,
        "question": "In which year did India gain independence?",
        "options": ["A) 1945", "B) 1947", "C) 1950", "D) 1952"],
        "correct_answer": "B",
    },
    {
        "level": 7,
        "prize": 80000,
        "question": "Who is known as the 'Father of the Nation' in India?",
        "options": ["A) Jawaharlal Nehru", "B) Subhas Chandra Bose", "C) Mahatma Gandhi", "D) Bhagat Singh"],
        "correct_answer": "C",
    },
    {
        "level": 8,
        "prize": 100000,
        "question": "What is the smallest prime number?",
        "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
        "correct_answer": "C",
    },
    # Hard Questions (Prize: ₹200,000 - ₹1,000,000)
    {
        "level": 9,
        "prize": 200000,
        "question": "Which planet is known as the 'Red Planet'?",
        "options": ["A) Venus", "B) Mars", "C) Mercury", "D) Jupiter"],
        "correct_answer": "B",
    },
    {
        "level": 10,
        "prize": 500000,
        "question": "What is the speed of light?",
        "options": ["A) 3 x 10^8 m/s", "B) 3 x 10^7 m/s", "C) 3 x 10^9 m/s", "D) 3 x 10^6 m/s"],
        "correct_answer": "A",
    },
    {
        "level": 11,
        "prize": 1000000,
        "question": "Who won the first Nobel Prize in Physics?",
        "options": ["A) Marie Curie", "B) Wilhelm Röntgen", "C) Albert Einstein", "D) Niels Bohr"],
        "correct_answer": "B",
    },
    {
        "level": 12,
        "prize": 1000000,
        "question": "What is the capital of Australia?",
        "options": ["A) Sydney", "B) Melbourne", "C) Canberra", "D) Brisbane"],
        "correct_answer": "C",
    },
]


class KBCPlayer:
    """Represents a KBC player"""
    
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.current_level = 0
        self.questions_answered = 0
        self.correct_answers = 0
    
    def add_score(self, amount):
        """Add score to the player"""
        self.score += amount
    
    def update_stats(self, is_correct):
        """Update player statistics"""
        self.questions_answered += 1
        if is_correct:
            self.correct_answers += 1
            self.current_level += 1
    
    def get_accuracy(self):
        """Calculate accuracy percentage"""
        if self.questions_answered == 0:
            return 0
        return (self.correct_answers / self.questions_answered) * 100
    
    def __str__(self):
        """String representation of player"""
        return f"{self.name} | Score: ₹{self.score:,} | Level: {self.current_level}"


class KBCGame:
    """Main KBC Game Class"""
    
    def __init__(self, player1_name, player2_name):
        self.player1 = KBCPlayer(player1_name)
        self.player2 = KBCPlayer(player2_name)
        self.current_player = self.player1
        self.other_player = self.player2
        self.question_index = 0
        self.max_questions = len(QUESTIONS)
    
    def clear_screen(self):
        """Clear console screen"""
        print("\n" * 2)
        print("=" * 80)
    
    def display_header(self):
        """Display game header"""
        self.clear_screen()
        print("╔" + "=" * 78 + "╗")
        print("║" + " " * 78 + "║")
        print("║" + "KBC - KAUN BANEGA CROREPATI (Two Player Edition)".center(78) + "║")
        print("║" + " " * 78 + "║")
        print("╚" + "=" * 78 + "╝")
    
    def display_player_status(self):
        """Display current status of both players"""
        print(f"\n📊 PLAYER STATUS:")
        print(f"  🎮 {self.player1}")
        print(f"  🎮 {self.player2}")
        print(f"\n🎯 Current Turn: {self.current_player.name}")
    
    def display_question(self, question_data):
        """Display the question and options"""
        print(f"\n📋 Question #{self.question_index + 1} | Prize: ₹{question_data['prize']:,}")
        print(f"Level {question_data['level']}/12")
        print(f"\n❓ {question_data['question']}\n")
        for option in question_data['options']:
            print(f"   {option}")
    
    def get_player_answer(self):
        """Get answer from current player"""
        while True:
            answer = input(f"\n{self.current_player.name}, Enter your answer (A/B/C/D): ").upper()
            if answer in ['A', 'B', 'C', 'D']:
                return answer
            print("❌ Invalid input! Please enter A, B, C, or D.")
    
    def check_answer(self, question_data, player_answer):
        """Check if the answer is correct"""
        correct_answer = question_data['correct_answer']
        is_correct = player_answer == correct_answer
        
        if is_correct:
            print(f"\n✅ CORRECT! The answer is {correct_answer}")
            self.current_player.add_score(question_data['prize'])
            self.current_player.update_stats(True)
        else:
            print(f"\n❌ WRONG! The correct answer is {correct_answer}")
            self.current_player.update_stats(False)
        
        return is_correct
    
    def switch_player(self):
        """Switch between players"""
        self.current_player, self.other_player = self.other_player, self.current_player
    
    def play_round(self):
        """Play a single round"""
        if self.question_index >= self.max_questions:
            return False
        
        self.display_header()
        self.display_player_status()
        
        question_data = QUESTIONS[self.question_index]
        self.display_question(question_data)
        
        player_answer = self.get_player_answer()
        is_correct = self.check_answer(question_data, player_answer)
        
        if is_correct:
            print(f"\n🎉 {self.current_player.name} moves to the next level!")
        else:
            print(f"\n😢 {self.current_player.name} answered incorrectly!")
        
        input("\nPress Enter to continue...")
        self.question_index += 1
        self.switch_player()
        
        return True
    
    def display_final_results(self):
        """Display final game results"""
        self.display_header()
        print("\n🏆 FINAL RESULTS 🏆\n")
        
        print(f"{'Player':<20} {'Score':<15} {'Level':<10} {'Accuracy':<15}")
        print("-" * 60)
        
        player1_accuracy = self.player1.get_accuracy()
        player2_accuracy = self.player2.get_accuracy()
        
        print(f"{self.player1.name:<20} ₹{self.player1.score:<13,} {self.player1.current_level:<9} {player1_accuracy:.1f}%")
        print(f"{self.player2.name:<20} ₹{self.player2.score:<13,} {self.player2.current_level:<9} {player2_accuracy:.1f}%")
        
        print("\n" + "=" * 60)
        
        if self.player1.score > self.player2.score:
            print(f"\n🥇 WINNER: {self.player1.name} with ₹{self.player1.score:,}!")
        elif self.player2.score > self.player1.score:
            print(f"\n🥇 WINNER: {self.player2.name} with ₹{self.player2.score:,}!")
        else:
            print(f"\n🤝 IT'S A TIE! Both players scored ₹{self.player1.score:,}!")
        
        print("\n" + "=" * 60 + "\n")
    
    def play(self):
        """Main game loop"""
        self.display_header()
        print("\n🎮 Welcome to KBC - Two Player Edition!")
        print(f"\n👥 Players: {self.player1.name} vs {self.player2.name}")
        print(f"📚 Total Questions: {self.max_questions}")
        print("\n🎯 Players will take turns answering questions.")
        print("💰 Correct answer = Points earned")
        print("❌ Wrong answer = No points\n")
        
        input("Press Enter to start the game...")
        
        # Play all questions
        while self.play_round():
            pass
        
        # Display final results
        self.display_final_results()


def main():
    """Main function to run the game"""
    print("\n" + "=" * 80)
    print("Welcome to KBC - Kaun Banega Crorepati (Two Player Edition)".center(80))
    print("=" * 80 + "\n")
    
    # Get player names
    player1_name = input("Enter Player 1 name: ").strip() or "Player 1"
    player2_name = input("Enter Player 2 name: ").strip() or "Player 2"
    
    # Create and play game
    game = KBCGame(player1_name, player2_name)
    game.play()
    
    # Ask to play again
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()
        if play_again in ['yes', 'y']:
            game = KBCGame(player1_name, player2_name)
            game.play()
        elif play_again in ['no', 'n']:
            print("\n🙏 Thank you for playing KBC! Goodbye!\n")
            break
        else:
            print("Please enter 'yes' or 'no'")


if __name__ == "__main__":
    main()
