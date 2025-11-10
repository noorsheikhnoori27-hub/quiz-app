import tkinter as tk
from tkinter import messagebox, ttk
import random
import os

# -------------------- Styling --------------------
# -------------------- Styling --------------------
BG_COLOR = "#DBC2AC"             # Soft beige background
HEADER_COLOR = "#414A37"         # Deep olive header
BUTTON_COLOR = "#99744A"         # Warm bronze buttons
BUTTON_HOVER = "#7f5f3a"         # Slightly darker bronze on hover
TEXT_COLOR = "#414A37"           # Deep olive text
CORRECT_COLOR = "#6A9A5C"        # Muted green for correct
WRONG_COLOR = "#C94C4C"          # Muted red for wrong
MUTED_COLOR = "#E6D9C8"          # Light beige for disabled
MUTED_TEXT_COLOR = "#7A6E5F"     # Muted brown-gray text
BUTTON_TEXT_COLOR = "#ffffff"    # White button text
ANSWER_PHASE_BG = "#F5EBDD"  # Light warm tone for answer feedback


# -------------------- Quiz Data --------------------
# -------------------- Quiz Data --------------------
QUESTIONS = [
    # General Knowledge - Easy
    {"question": "What is the capital of France?", "options": ["Paris", "London", "Berlin", "Rome"], "answer": "Paris", "category": "General Knowledge", "difficulty": "Easy"},
    {"question": "Which country uses the Yen?", "options": ["Japan", "China", "South Korea", "Thailand"], "answer": "Japan", "category": "General Knowledge", "difficulty": "Easy"},
    {"question": "Which ocean is the largest?", "options": ["Pacific", "Atlantic", "Indian", "Arctic"], "answer": "Pacific", "category": "General Knowledge", "difficulty": "Easy"},
    {"question": "Which planet is closest to the Sun?", "options": ["Mercury",
 "Venus", "Earth", "Mars"], "answer": "Mercury", "category": "General Knowledge", "difficulty": "Easy"},
    {"question": "How many continents are there?", "options": ["7", "5", "6", "8"], "answer": "7", "category": "General Knowledge", "difficulty": "Easy"},

    # General Knowledge - Medium
    {"question": "Which country hosted the 2016 Olympics?", "options": ["Brazil", "China", "UK", "Russia"], "answer": "Brazil", "category": "General Knowledge", "difficulty": "Medium"},
    {"question": "What is the currency of India?", "options": ["Rupee", "Taka", "Yuan", "Ringgit"], "answer": "Rupee", "category": "General Knowledge", "difficulty": "Medium"},
    {"question": "Which desert is the largest?", "options": ["Sahara", "Gobi", "Arctic", "Kalahari"], "answer": "Sahara", "category": "General Knowledge", "difficulty": "Medium"},
    {"question": "Which river is the longest?", "options": ["Nile", "Amazon", "Yangtze", "Mississippi"], "answer": "Nile", "category": "General Knowledge", "difficulty": "Medium"},
    {"question": "Which country has the most population?", "options": ["China", "India", "USA", "Indonesia"], "answer": "China", "category": "General Knowledge", "difficulty": "Medium"},

    # General Knowledge - Hard
    {"question": "Which year did World War II end?", "options": ["1945", "1939", "1950", "1942"], "answer": "1945", "category": "General Knowledge", "difficulty": "Hard"},
    {"question": "Who discovered gravity?", "options": ["Newton", "Einstein", "Galileo", "Kepler"], "answer": "Newton", "category": "General Knowledge", "difficulty": "Hard"},
    {"question": "Which country has the most official languages?", "options": ["South Africa", "India", "Switzerland", "Canada"], "answer": "South Africa", "category": "General Knowledge", "difficulty": "Hard"},
    {"question": "Which is the smallest country by area?", "options": ["Vatican City", "Monaco", "San Marino", "Liechtenstein"], "answer": "Vatican City", "category": "General Knowledge", "difficulty": "Hard"},
    {"question": "Which element has the chemical symbol 'Fe'?", "options": ["Iron", "Fluorine", "Francium", "Fermium"], "answer": "Iron", "category": "General Knowledge", "difficulty": "Hard"},

    # Literature - Easy
    {"question": "Who wrote 'Romeo and Juliet'?", "options": ["Shakespeare", "Hemingway", "Tolkien", "Rowling"], "answer": "Shakespeare", "category": "Literature", "difficulty": "Easy"},
    {"question": "Who wrote 'Harry Potter'?", "options": ["Rowling", "Tolkien", "Lewis", "Martin"], "answer": "Rowling", "category": "Literature", "difficulty": "Easy"},
    {"question": "Who wrote 'The Hobbit'?", "options": ["Tolkien", "Rowling", "Lewis", "Shakespeare"], "answer": "Tolkien", "category": "Literature", "difficulty": "Easy"},
    {"question": "Who wrote 'The Lion, the Witch and the Wardrobe'?", "options": ["Lewis", "Rowling", "Tolkien", "Shakespeare"], "answer": "Lewis", "category": "Literature", "difficulty": "Easy"},
    {"question": "Who wrote 'Hamlet'?", "options": ["Shakespeare", "Hemingway", "Dickens", "Twain"], "answer": "Shakespeare", "category": "Literature", "difficulty": "Easy"},

    # Literature - Medium
    {"question": "Who wrote '1984'?", "options": ["Orwell", "Huxley", "Bradbury", "Atwood"], "answer": "Orwell", "category": "Literature", "difficulty": "Medium"},
    {"question": "Who wrote 'Pride and Prejudice'?", "options": ["Austen", "Bronte", "Dickens", "Woolf"], "answer": "Austen", "category": "Literature", "difficulty": "Medium"},
    {"question": "Who wrote 'Jane Eyre'?", "options": ["Bronte", "Austen", "Dickens", "Woolf"], "answer": "Bronte", "category": "Literature", "difficulty": "Medium"},
    {"question": "Who wrote 'The Raven'?", "options": ["Poe", "Frost", "Whitman", "Shelley"], "answer": "Poe", "category": "Literature", "difficulty": "Medium"},
    {"question": "Who wrote 'Great Expectations'?", "options": ["Dickens", "Twain", "Austen", "Bronte"], "answer": "Dickens", "category": "Literature", "difficulty": "Medium"},
    # Literature - Hard
    {"question": "Who wrote 'Paradise Lost'?", "options": ["Milton", "Dante", "Homer", "Virgil"], "answer": "Milton", "category": "Literature", "difficulty": "Hard"},
    {"question": "Who wrote 'Ulysses'?", "options": ["Joyce", "Kafka", "Woolf", "Proust"], "answer": "Joyce", "category": "Literature", "difficulty": "Hard"},
    {"question": "Who wrote 'The Divine Comedy'?", "options": ["Dante", "Milton", "Virgil", "Homer"], "answer": "Dante", "category": "Literature", "difficulty": "Hard"},
    {"question": "Who wrote 'Les Misérables'?", "options": ["Hugo", "Zola", "Balzac", "Camus"], "answer": "Hugo", "category": "Literature", "difficulty": "Hard"},
    {"question": "Who wrote 'Don Quixote'?", "options": ["Cervantes", "Goethe", "Tolstoy", "Flaubert"], "answer": "Cervantes", "category": "Literature", "difficulty": "Hard"},

    # Science - Easy
    {"question": "What gas do plants absorb?", "options": ["Carbon Dioxide", "Oxygen", "Nitrogen", "Hydrogen"], "answer": "Carbon Dioxide", "category": "Science", "difficulty": "Easy"},
    {"question": "What is H2O?", "options": ["Water", "Oxygen", "Hydrogen", "Salt"], "answer": "Water", "category": "Science", "difficulty": "Easy"},
    {"question": "Which organ pumps blood?", "options": ["Heart", "Lungs", "Brain", "Kidney"], "answer": "Heart", "category": "Science", "difficulty": "Easy"},
    {"question": "What is the nearest star?", "options": ["Sun", "Alpha Centauri", "Sirius", "Betelgeuse"], "answer": "Sun", "category": "Science", "difficulty": "Easy"},
    {"question": "What is Newton famous for?", "options": ["Gravity", "Electricity", "Evolution", "Relativity"], "answer": "Gravity", "category": "Science", "difficulty": "Easy"},
# Science - Medium
{"question": "What is the chemical symbol for Sodium?", "options": ["Na", "S", "So", "Sn"], "answer": "Na", "category": "Science", "difficulty": "Medium"},
{"question": "Which part of the plant conducts photosynthesis?", "options": ["Leaves", "Roots", "Stem", "Flowers"], "answer": "Leaves", "category": "Science", "difficulty": "Medium"},
{"question": "What is the boiling point of water in Celsius?", "options": ["100", "90", "80", "120"], "answer": "100", "category": "Science", "difficulty": "Medium"},
{"question": "Which gas is most abundant in Earth's atmosphere?", "options": ["Nitrogen", "Oxygen", "Carbon Dioxide", "Hydrogen"], "answer": "Nitrogen", "category": "Science", "difficulty": "Medium"},
{"question": "Which vitamin is produced when skin is exposed to sunlight?", "options": ["Vitamin D", "Vitamin C", "Vitamin A", "Vitamin B12"], "answer": "Vitamin D", "category": "Science", "difficulty": "Medium"},

    # Science - Hard
    {"question": "What is the atomic number of Oxygen?", "options": ["8", "6", "10", "12"], "answer": "8", "category": "Science", "difficulty": "Hard"},
    {"question": "What is the formula for methane?", "options": ["CH4", "C2H6", "CO2", "H2O"], "answer": "CH4", "category": "Science", "difficulty": "Hard"},
    {"question": "What is the SI unit of force?", "options": ["Newton", "Joule", "Pascal", "Watt"], "answer": "Newton", "category": "Science", "difficulty": "Hard"},
    {"question": "What is the speed of sound in air?", "options": ["343 m/s", "300 m/s", "400 m/s", "500 m/s"], "answer": "343 m/s", "category": "Science", "difficulty": "Hard"},
    {"question": "What is the pH of pure water?", "options": ["7", "6", "8", "5"], "answer": "7", "category": "Science", "difficulty": "Hard"},
# Geography - Easy
{"question": "Which continent is Egypt in?", "options": ["Africa", "Asia", "Europe", "South America"], "answer": "Africa", "category": "Geography", "difficulty": "Easy"},
{"question": "What is the capital of Italy?", "options": ["Rome", "Paris", "Madrid", "Berlin"], "answer": "Rome", "category": "Geography", "difficulty": "Easy"},
{"question": "Which country is famous for tulips and windmills?", "options": ["Netherlands", "Germany", "France", "Belgium"], "answer": "Netherlands", "category": "Geography", "difficulty": "Easy"},
{"question": "Which ocean is on the west coast of the US?", "options": ["Pacific", "Atlantic", "Indian", "Arctic"], "answer": "Pacific", "category": "Geography", "difficulty": "Easy"},
{"question": "Which country is known as the Land of the Rising Sun?", "options": ["Japan", "China", "Thailand", "Vietnam"], "answer": "Japan", "category": "Geography", "difficulty": "Easy"},

    # Geography - Medium
    {"question": "Which country has the most islands?", "options": ["Sweden", "Indonesia", "Canada", "Philippines"], "answer": "Sweden", "category": "Geography", "difficulty": "Medium"},
    {"question": "Which US state is the largest?", "options": ["Alaska", "Texas", "California", "Montana"], "answer": "Alaska", "category": "Geography", "difficulty": "Medium"},
    {"question": "Which country borders both Germany and France?", "options": ["Belgium", "Switzerland", "Austria", "Luxembourg"], "answer": "Luxembourg", "category": "Geography", "difficulty": "Medium"},
    {"question": "Which river flows through Paris?", "options": ["Seine", "Thames", "Danube", "Rhine"], "answer": "Seine", "category": "Geography", "difficulty": "Medium"},
    {"question": "Which country has the most volcanoes?", "options": ["Indonesia", "Japan", "USA", "Italy"], "answer": "Indonesia", "category": "Geography", "difficulty": "Medium"},
# Geography - Hard
    {"question": "Which country has the most time zones?", "options": ["France", "Russia", "USA", "China"],
     "answer": "France", "category": "Geography", "difficulty": "Hard"},
    {"question": "What is the deepest point in the ocean?",
     "options": ["Mariana Trench", "Tonga Trench", "Puerto Rico Trench", "Java Trench"], "answer": "Mariana Trench",
     "category": "Geography", "difficulty": "Hard"},
    {"question": "Which is the longest mountain range?", "options": ["Andes", "Himalayas", "Rockies", "Alps"],
     "answer": "Andes", "category": "Geography", "difficulty": "Hard"},
    {"question": "Which desert is the coldest?", "options": ["Antarctic", "Gobi", "Sahara", "Karakum"],
     "answer": "Antarctic", "category": "Geography", "difficulty": "Hard"},
    {"question": "Which country has the most neighbors?", "options": ["Russia", "China", "Brazil", "Germany"],
     "answer": "China", "category": "Geography", "difficulty": "Hard"},
    # Math - Easy
{"question": "What is 5 × 3?", "options": ["15", "8", "10", "20"], "answer": "15", "category": "Math", "difficulty": "Easy"},
{"question": "What is 10 ÷ 2?", "options": ["5", "2", "10", "20"], "answer": "5", "category": "Math", "difficulty": "Easy"},
{"question": "What is the square of 4?", "options": ["16", "8", "12", "20"], "answer": "16", "category": "Math", "difficulty": "Easy"},
{"question": "What is 7 + 6?", "options": ["13", "12", "14", "15"], "answer": "13", "category": "Math", "difficulty": "Easy"},
{"question": "What is 9 - 3?", "options": ["6", "5", "7", "4"], "answer": "6", "category": "Math", "difficulty": "Easy"},
# Math - medium
{"question": "What is 12 × 12?", "options": ["144", "124", "132", "156"], "answer": "144", "category": "Math", "difficulty": "Medium"},
{"question": "What is the cube of 3?", "options": ["27", "9", "18", "36"], "answer": "27", "category": "Math", "difficulty": "Medium"},
{"question": "What is 15% of 200?", "options": ["30", "25", "35", "40"], "answer": "30", "category": "Math", "difficulty": "Medium"},
{"question": "What is the square root of 81?", "options": ["9", "8", "7", "6"], "answer": "9", "category": "Math", "difficulty": "Medium"},
{"question": "What is 3² + 4²?", "options": ["25", "12", "16", "20"], "answer": "25", "category": "Math", "difficulty": "Medium"},

    # Math - Hard
    {"question": "What is the derivative of ln(x)?", "options": ["1/x", "x", "ln(x)", "x^2"], "answer": "1/x", "category": "Math", "difficulty": "Hard"},
    {"question": "What is the integral of cos(x)?", "options": ["sin(x)", "-sin(x)", "cos(x)", "-cos(x)"], "answer": "sin(x)", "category": "Math", "difficulty": "Hard"},
    {"question": "What is Euler's number?", "options": ["2.718", "3.14", "1.618", "1.414"], "answer": "2.718", "category": "Math", "difficulty": "Hard"},
    {"question": "What is the square root of 256?", "options": ["16", "14", "18", "12"], "answer": "16", "category": "Math", "difficulty": "Hard"},
    {"question": "What is the value of log(1)?", "options": ["0", "1", "-1", "Undefined"], "answer": "0", "category": "Math", "difficulty": "Hard"},
    # Technology - Easy
{"question": "What does 'www' stand for?", "options": ["World Wide Web", "Web World Wide", "Wide Web World", "World Web Wide"], "answer": "World Wide Web", "category": "Technology", "difficulty": "Easy"},
{"question": "What device is used to input text?", "options": ["Keyboard", "Monitor", "Mouse", "Printer"], "answer": "Keyboard", "category": "Technology", "difficulty": "Easy"},
{"question": "Which company makes Windows OS?", "options": ["Microsoft", "Apple", "Google", "IBM"], "answer": "Microsoft", "category": "Technology", "difficulty": "Easy"},
{"question": "What does USB stand for?", "options": ["Universal Serial Bus", "United System Board", "Universal System Base", "User Service Bus"], "answer": "Universal Serial Bus", "category": "Technology", "difficulty": "Easy"},
{"question": "What does Wi-Fi allow you to do?", "options": ["Connect to the internet", "Print documents", "Play music", "Charge devices"], "answer": "Connect to the internet", "category": "Technology", "difficulty": "Easy"},

    # Technology - Medium
    {"question": "What does CPU stand for?", "options": ["Central Processing Unit", "Computer Power Unit", "Control Program Unit", "Core Processing Unit"], "answer": "Central Processing Unit", "category": "Technology", "difficulty": "Medium"},
    {"question": "What does URL stand for?", "options": ["Uniform Resource Locator", "Universal Reference Link", "User Remote Login", "Unified Routing Layer"], "answer": "Uniform Resource Locator", "category": "Technology", "difficulty": "Medium"},
    {"question": "What does HTTP stand for?", "options": ["HyperText Transfer Protocol", "HighText Transfer Protocol", "HyperTool Transfer Protocol", "HyperText Transmission Protocol"], "answer": "HyperText Transfer Protocol", "category": "Technology", "difficulty": "Medium"},
    {"question": "What does SSD stand for?", "options": ["Solid State Drive", "Secure Storage Device", "System Storage Disk", "Super Speed Drive"], "answer": "Solid State Drive", "category": "Technology", "difficulty": "Medium"},
    {"question": "What does GUI stand for?", "options": ["Graphical User Interface", "General User Interface", "Global User Interface", "Graphic Utility Interface"], "answer": "Graphical User Interface", "category": "Technology", "difficulty": "Medium"},

    # Technology - Hard
    {"question": "Who invented the World Wide Web?", "options": ["Tim Berners-Lee", "Bill Gates", "Steve Jobs", "Linus Torvalds"], "answer": "Tim Berners-Lee", "category": "Technology", "difficulty": "Hard"},
    {"question": "What year was the first iPhone released?", "options": ["2007", "2005", "2008", "2006"], "answer": "2007", "category": "Technology", "difficulty": "Hard"},
    {"question": "What does AI stand for?", "options": ["Artificial Intelligence", "Automated Interface", "Advanced Integration", "Analog Input"], "answer": "Artificial Intelligence", "category": "Technology", "difficulty": "Hard"},
    {"question": "What is the name of the first computer virus?", "options": ["Creeper", "ILOVEYOU", "Melissa", "Stuxnet"], "answer": "Creeper", "category": "Technology", "difficulty": "Hard"},
    {"question": "What programming language is known for web development?", "options": ["JavaScript", "Python", "C++", "Java"], "answer": "JavaScript", "category": "Technology", "difficulty": "Hard"}
]

# -------------------- App Logic --------------------
class QuizApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Quiz App")
        self.geometry("800x600")
        self.configure(bg="#ffffff")
        self.resizable(True, True)

        self.category = None
        self.difficulty = None
        self.questions = []
        self.current_q = 0
        self.score = 0
        self.correct_answer = None
        self.timer_seconds = 20
        self.timer_id = None
        self.selected_option = None
        self.option_buttons = []

        self.create_start_screen()

    def create_start_screen(self):
        self.start_frame = tk.Frame(self, bg=BG_COLOR)
        self.start_frame.pack(expand=True)

        tk.Label(self.start_frame, text="🎯 Choose Your Quiz Settings", font=("Verdana", 22, "bold"), bg=BG_COLOR, fg=TEXT_COLOR).pack(pady=30)

        tk.Label(self.start_frame, text="📚 Category:", font=("Verdana", 14), bg=BG_COLOR, fg=TEXT_COLOR).pack(pady=(10, 0))
        self.category_var = tk.StringVar()
        categories = sorted(set(q["category"] for q in QUESTIONS))
        self.category_menu = ttk.Combobox(self.start_frame, textvariable=self.category_var, values=categories, state="readonly", font=("Verdana", 12))
        self.category_menu.pack(pady=10)

        tk.Label(self.start_frame, text="🎯 Difficulty:", font=("Verdana", 14), bg=BG_COLOR, fg=TEXT_COLOR).pack(pady=(20, 0))
        self.difficulty_var = tk.StringVar()
        self.difficulty_menu = ttk.Combobox(self.start_frame, textvariable=self.difficulty_var, values=["Easy", "Medium", "Hard"], state="readonly", font=("Verdana", 12))
        self.difficulty_menu.pack(pady=10)

        start_btn = tk.Button(self.start_frame, text="🚀 Start Quiz", font=("Verdana", 14, "bold"), bg=BUTTON_COLOR, fg=BUTTON_TEXT_COLOR, activebackground=BUTTON_HOVER, activeforeground="white", padx=20, pady=10, bd=0, relief="flat", cursor="hand2", command=self.start_quiz)
        start_btn.pack(pady=30)

    def start_quiz(self):
        self.category = self.category_var.get()
        self.difficulty = self.difficulty_var.get()

        if not self.category or not self.difficulty:
            messagebox.showwarning("⚠️ Selection Required", "Please select both a category and a difficulty level to begin.")
            return

        filtered = [q for q in QUESTIONS if q["category"] == self.category and q["difficulty"] == self.difficulty]
        if len(filtered) < 5:
            messagebox.showinfo("📦 Not Enough Questions", f"Sorry! The category '{self.category}' doesn't have 5 questions for '{self.difficulty}' difficulty.\n\nTry selecting a different difficulty or category.")
            return

        self.questions = random.sample(filtered, 5)
        self.start_frame.destroy()
        self.create_quiz_widgets()
        self.show_question()

    def create_quiz_widgets(self):
        self.header_frame = tk.Frame(self, bg=HEADER_COLOR, height=70)
        self.header_frame.pack(fill="x")

        self.header_label = tk.Label(self.header_frame, text="📝 Quiz Time!", font=("Arial", 22, "bold"), bg=HEADER_COLOR, fg="white")
        self.header_label.pack(side="left", padx=20, pady=15)

        self.score_label = tk.Label(self.header_frame, text="Score: 0", font=("Arial", 16, "bold"), bg=HEADER_COLOR, fg="white")
        self.score_label.pack(side="right", padx=20, pady=15)

        self.content_frame = tk.Frame(self, bg="#ffffff", padx=40, pady=30)
        self.content_frame.pack(fill="both", expand=True)

        self.question_label = tk.Label(self.content_frame, text="", font=("Arial", 16, "bold"), bg="#ffffff", fg="#2c3e50", wraplength=700, justify="center")
        self.question_label.pack(pady=20)

        self.timer_label = tk.Label(self.content_frame, text="", font=("Arial", 14), bg="#ffffff", fg="#e67e22")
        self.timer_label.pack()

        self.options_frame = tk.Frame(self.content_frame, bg="#ffffff")
        self.options_frame.pack(pady=10)

        self.option_buttons = []
        for _ in range(4):
            btn = tk.Button(self.options_frame, text="", font=("Verdana", 14), bg=BUTTON_COLOR, fg=BUTTON_TEXT_COLOR, activebackground=BUTTON_HOVER, activeforeground="white", width=35, pady=12, bd=0, relief="flat", cursor="hand2", highlightthickness=0, borderwidth=5)
            btn.pack(pady=8)
            btn.config(command=lambda b=btn: self.select_option(b))
            self.option_buttons.append(btn)

        self.confirm_btn = tk.Button(self.content_frame, text="✅ Confirm Answer", font=("Verdana", 14, "bold"), bg=CORRECT_COLOR, fg="white", command=self.confirm_answer)
        self.confirm_btn.pack(pady=20)

    def show_question(self):
        if self.current_q >= len(self.questions):
            self.show_results()
            return

        q_data = self.questions[self.current_q]
        options = q_data["options"][:]
        random.shuffle(options)
        self.correct_answer = q_data["answer"]
        self.selected_option = None
        self.question_label.config(text=f"Question {self.current_q + 1} of {len(self.questions)}:\n{q_data['question']}")
        self.score_label.config(text=f"Score: {self.score}")
        self.timer_seconds = 20
        self.update_timer()

        for btn, option in zip(self.option_buttons, options):
            btn.config(text=option, bg=BUTTON_COLOR, fg="white", state="normal")

    def select_option(self, button):
        self.selected_option = button["text"]
        for btn in self.option_buttons:
            btn.config(bg=BUTTON_COLOR)
        button.config(bg="#f39c12")

    def confirm_answer(self):
        if self.selected_option is None:
            messagebox.showinfo("No Selection", "Please select an option before confirming.")
            return
        selected_btn = None
        for btn in self.option_buttons:
            if btn["text"] == self.selected_option:
                selected_btn = btn
                break
        self.check_answer(self.selected_option, selected_btn)

    def update_timer(self):
        self.timer_label.config(text=f"⏱️ Time left: {self.timer_seconds} sec")
        if self.timer_seconds > 0:
            self.timer_seconds -= 1
            self.timer_id = self.after(1000, self.update_timer)
        else:
            self.check_answer(None, None)

    def check_answer(self, selected_option, selected_button):
        if self.timer_id:
            self.after_cancel(self.timer_id)

        # Change background to indicate answer phase
        self.content_frame.config(bg=ANSWER_PHASE_BG)
        self.options_frame.config(bg=ANSWER_PHASE_BG)
        self.question_label.config(bg=ANSWER_PHASE_BG)
        self.timer_label.config(bg=ANSWER_PHASE_BG)

        is_correct = (selected_option == self.correct_answer)

        for btn in self.option_buttons:
            btn.config(state="disabled")
            if btn["text"] == self.correct_answer:
                btn.config(bg=CORRECT_COLOR, fg="white")
            elif btn["text"] == selected_option and not is_correct:
                btn.config(bg=WRONG_COLOR, fg="white")
            else:
                btn.config(bg=MUTED_COLOR, fg=MUTED_TEXT_COLOR)

        if is_correct:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")

        self.after(1500, self.next_question)

    def next_question(self):
        self.current_q += 1
        self.show_question()

    def show_results(self):
        high_score = self.get_high_score()
        new_high = False

        if self.score > high_score:
            self.save_high_score(self.score)
            new_high = True

        msg = f"🎉 You scored {self.score} out of {len(self.questions)}!\n"
        msg += "🏆 New High Score!" if new_high else f"High Score: {high_score}"

        result = messagebox.askyesno("Quiz Completed", msg + "\n\nWould you like to play again?")
        if result:
            self.restart_quiz()
        else:
            self.destroy()

    def get_high_score(self):
        if not os.path.exists("highscore.txt"):
            return 0
        try:
            with open("highscore.txt", "r") as f:
                return int(f.read().strip())
        except:
            return 0
    def save_high_score(self, score):
     with open("highscore.txt", "w") as f:
          f.write(str(score))
    def restart_quiz(self):
    # Reset all state
     self.category = None
     self.difficulty = None
     self.questions = []
     self.current_q = 0
     self.score = 0
     self.correct_answer = None
     self.selected_option = None
     self.timer_seconds = 20
     self.timer_id = None

    # Safely destroy quiz UI if it exists
     try:
        self.content_frame.destroy()
     except:
        pass
     try:
        self.header_frame.destroy()
     except:
        pass

    # Rebuild start screen
     self.create_start_screen()



if __name__ == "__main__":
            app = QuizApp()
            app.mainloop()
