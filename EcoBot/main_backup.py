import tkinter as tk
import random
from datetime import date

#  COLORS 

BG = "#F5F7EF"
DARK_GREEN = "#205C43"
GREEN = "#367D5B"
LIGHT_GREEN = "#D2E5CC"
USER_GREEN = "#B1CCB3"
WHITE = "#FFFFFF"
TEXT = "#26392D"
MUTED = "#728074"
BORDER = "#E0E7DA"
ORANGE = "#E9A85B"

#  ECOBOT KNOWLEDGE

RESPONSES = {
    "hello": (
        "Hello! 🌿 I'm EcoBot, your eco-friendly living assistant. "
        "Ask me about recycling, waste sorting, saving water, "
        "energy conservation, or sustainable living."
    ),
    "plastic": (
        "♻️ PLASTIC RECYCLING\n\n"
        "• Check whether your local recycling service accepts the item.\n"
        "• Empty and rinse containers before recycling.\n"
        "• Keep plastic away from food waste.\n"
        "• Avoid single-use plastics when possible.\n\n"
        "Remember: not every type of plastic is recyclable everywhere."
    ),
    "paper": (
        "📄 PAPER AND CARDBOARD\n\n"
        "• Keep paper dry and clean.\n"
        "• Flatten cardboard boxes.\n"
        "• Keep greasy or food-soiled paper out of ordinary paper recycling "
        "unless your local service accepts it."
    ),
    "glass": (
        "🫙 GLASS RECYCLING\n\n"
        "• Reuse glass jars and bottles when practical.\n"
        "• Separate accepted glass containers from general waste.\n"
        "• Broken glass can be dangerous, so wrap and handle it carefully.\n"
        "• Follow your local collection rules."
    ),
    "organic": (
        "🍃 ORGANIC WASTE\n\n"
        "Fruit peels, vegetable scraps, and many other food scraps can "
        "often be composted.\n\n"
        "• Use a suitable compost bin.\n"
        "• Mix green materials with dry brown materials.\n"
        "• Avoid meat, dairy, and oily food unless your composting system "
        "is designed to handle them."
    ),
    "water": (
        "💧 SIMPLE WAYS TO SAVE WATER\n\n"
        "• Turn off the tap while brushing your teeth.\n"
        "• Repair leaking taps.\n"
        "• Take shorter showers where applicable.\n"
        "• Water plants when evaporation is lower.\n"
        "• Reuse suitable water for plants when it is safe to do so."
    ),
    "energy": (
        "⚡ SAVE ELECTRICITY\n\n"
        "• Switch off unused lights and appliances.\n"
        "• Use LED bulbs.\n"
        "• Unplug chargers when they are not needed, where practical.\n"
        "• Use natural light and ventilation when possible.\n"
        "• Choose energy-efficient appliances when replacing old ones."
    ),
    "food": (
        "🥗 REDUCE FOOD WASTE\n\n"
        "• Plan meals before shopping.\n"
        "• Store food properly.\n"
        "• Use older food first when it is still safe to eat.\n"
        "• Freeze suitable leftovers.\n"
        "• Compost suitable food scraps."
    ),
    "transport": (
        "🚲 GREENER TRANSPORT\n\n"
        "• Walk or cycle for suitable short trips.\n"
        "• Use public transport when practical.\n"
        "• Share rides when possible.\n"
        "• Combine errands to reduce unnecessary journeys."
    ),
    "climate": (
        "🌍 HELP THE PLANET\n\n"
        "Climate change is strongly driven by greenhouse gas emissions.\n\n"
        "You can help by reducing energy waste, avoiding unnecessary "
        "consumption, reducing food waste, and choosing lower-emission "
        "transport when practical. Small actions matter most when "
        "they become consistent habits."
    ),
    "recycle": (
        "♻️ THE THREE Rs\n\n"
        "1. REDUCE: Buy only what you need.\n"
        "2. REUSE: Repair, refill, or donate usable items.\n"
        "3. RECYCLE: Separate accepted materials according to local rules.\n\n"
        "Reducing and reusing are often better than recycling alone."
    ),
    "tip": (
        "🌱 YOUR ECO TIP\n\n"
        "Carry a reusable water bottle today instead of buying "
        "a single-use plastic bottle, if it is practical and safe."
    ),
    "help": (
        "🌿 Here are some things you can ask me:\n\n"
        "• How can I recycle plastic?\n"
        "• How can I save water?\n"
        "• How do I save electricity?\n"
        "• What can I compost?\n"
        "• How can I reduce food waste?\n"
        "• Give me an eco tip.\n"
        "• Give me an eco challenge."
    ),
}

CHALLENGES = [
    "Carry a reusable water bottle today.",
    "Switch off lights when leaving a room.",
    "Avoid one unnecessary single-use plastic item.",
    "Separate recyclable waste correctly.",
    "Take a reusable bag when shopping.",
    "Check your taps for leaks.",
    "Plan a meal to avoid food waste.",
    "Walk for a short journey if it is safe and practical.",
    "Reuse a container instead of throwing it away.",
    "Spend five minutes learning about local wildlife."
]


def get_response(message):
    """Return a response using simple keyword-based rules."""

    msg = message.lower().strip()

    if not msg:
        return "Please type a question so I can help. 🌿"

    if any(word in msg for word in ["challenge", "mission", "task"]):
        return "Click the 'Daily Eco Challenge' button below to get a mission! 🌱"

    if any(word in msg for word in ["hello", "hi", "hey", "good morning"]):
        return RESPONSES["hello"]

    if any(word in msg for word in ["help", "what can you do", "topics"]):
        return RESPONSES["help"]

    if any(word in msg for word in ["plastic", "bottle", "polythene"]):
        return RESPONSES["plastic"]

    if any(word in msg for word in ["paper", "cardboard"]):
        return RESPONSES["paper"]

    if any(word in msg for word in ["glass", "jar"]):
        return RESPONSES["glass"]

    if any(word in msg for word in ["compost", "organic", "food scraps"]):
        return RESPONSES["organic"]

    if any(word in msg for word in ["water", "tap", "shower"]):
        return RESPONSES["water"]

    if any(word in msg for word in ["electricity", "energy", "light", "power"]):
        return RESPONSES["energy"]

    if any(word in msg for word in ["food waste", "leftover", "food waste"]):
        return RESPONSES["food"]

    if any(word in msg for word in ["transport", "travel", "vehicle", "bus", "bike"]):
        return RESPONSES["transport"]

    if any(word in msg for word in ["climate", "global warming", "planet"]):
        return RESPONSES["climate"]

    if any(word in msg for word in ["recycle", "recycling", "reuse", "reduce"]):
        return RESPONSES["recycle"]

    if any(word in msg for word in ["tip", "advice", "suggestion"]):
        return RESPONSES["tip"]

    return (
        "I'm not sure about that question yet. 🌱\n\n"
        "Try asking about recycling, plastic, paper, compost, "
        "saving water, electricity, food waste, or climate change.\n\n"
        "You can also click 'Help & Topics' to see what I know."
    )


# -------------------- MAIN WINDOW --------------------

root = tk.Tk()
root.title("EcoBot | Eco-Friendly Assistant")
root.geometry("1000x760")
root.minsize(760, 600)
root.configure(bg=BG)

points = 0
completed_challenges = set()
current_challenge = None


# -------------------- HEADER --------------------

header = tk.Frame(root, bg=DARK_GREEN, padx=24, pady=16)
header.pack(fill="x")

brand = tk.Frame(header, bg=DARK_GREEN)
brand.pack(side="left")

tk.Label(
    brand,
    text="🌿  EcoBot",
    font=("Segoe UI", 23, "bold"),
    bg=DARK_GREEN,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    brand,
    text="YOUR FRIENDLY GUIDE TO A GREENER PLANET",
    font=("Segoe UI", 9),
    bg=DARK_GREEN,
    fg="#D6E8D7"
).pack(anchor="w", pady=(3, 0))

points_label = tk.Label(
    header,
    text="🌟 0 Green Points",
    font=("Segoe UI", 11, "bold"),
    bg="#E4F0DF",
    fg=DARK_GREEN,
    padx=12,
    pady=9
)
points_label.pack(side="right")


# -------------------- INTRODUCTION --------------------

intro = tk.Frame(root, bg=BG, padx=22, pady=13)
intro.pack(fill="x")

tk.Label(
    intro,
    text="Let's make greener choices together.",
    font=("Segoe UI", 15, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w")

tk.Label(
    intro,
    text="Ask a question or choose a topic to get started.",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(anchor="w", pady=(3, 0))


# -------------------- CHAT AREA --------------------

chat_outer = tk.Frame(
    root,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)
chat_outer.pack(fill="both", expand=True, padx=22, pady=(0, 10))

canvas = tk.Canvas(chat_outer, bg=WHITE, highlightthickness=0)
scrollbar = tk.Scrollbar(
    chat_outer, orient="vertical", command=canvas.yview
)

chat_frame = tk.Frame(canvas, bg=WHITE)

chat_window = canvas.create_window(
    (0, 0), window=chat_frame, anchor="nw"
)

canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=8)
scrollbar.pack(side="right", fill="y")


def update_scroll_region(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))


def resize_chat_frame(event):
    canvas.itemconfigure(chat_window, width=event.width)


chat_frame.bind("<Configure>", update_scroll_region)
canvas.bind("<Configure>", resize_chat_frame)


def add_message(sender, message, is_user=False):
    """Add a styled message bubble to the conversation."""

    row = tk.Frame(chat_frame, bg=WHITE)
    row.pack(fill="x", padx=12, pady=7)

    bubble_color = USER_GREEN if is_user else LIGHT_GREEN
    bubble = tk.Frame(row, bg=bubble_color, padx=12, pady=9)

    if is_user:
        bubble.pack(side="right", anchor="e", padx=(65, 0))
    else:
        bubble.pack(side="left", anchor="w", padx=(0, 65))

    tk.Label(
        bubble,
        text=sender,
        font=("Segoe UI", 9, "bold"),
        bg=bubble_color,
        fg=DARK_GREEN
    ).pack(anchor="w")

    tk.Label(
        bubble,
        text=message,
        font=("Segoe UI", 10),
        bg=bubble_color,
        fg=TEXT,
        justify="left",
        anchor="w",
        wraplength=570
    ).pack(anchor="w", pady=(4, 0))

    canvas.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    canvas.yview_moveto(1.0)


# -------------------- CHAT FUNCTIONALITY --------------------

def send_message(event=None):
    message = message_entry.get().strip()

    if not message:
        return

    message_entry.delete(0, tk.END)

    add_message("You", message, is_user=True)

    response = get_response(message)
    root.after(250, lambda: add_message("🌿 EcoBot", response))

    message_entry.focus_set()


def ask_question(question):
    message_entry.delete(0, tk.END)
    message_entry.insert(0, question)
    send_message()


def clear_chat():
    for widget in chat_frame.winfo_children():
        widget.destroy()

    add_message(
        "🌿 EcoBot",
        "Fresh start! 🌱 What would you like to learn about today?"
    )


# -------------------- QUICK QUESTIONS --------------------

quick_frame = tk.Frame(root, bg=BG, padx=22, pady=5)
quick_frame.pack(fill="x")

tk.Label(
    quick_frame,
    text="QUICK QUESTIONS",
    font=("Segoe UI", 9, "bold"),
    bg=BG,
    fg=MUTED
).pack(anchor="w", pady=(0, 7))

quick_buttons = tk.Frame(quick_frame, bg=BG)
quick_buttons.pack(fill="x")

quick_questions = [
    "Recycle plastic",
    "Save water",
    "Save electricity",
    "Eco tip"
]

for question in quick_questions:
    tk.Button(
        quick_buttons,
        text=question,
        font=("Segoe UI", 9),
        bg=WHITE,
        fg=DARK_GREEN,
        activebackground=LIGHT_GREEN,
        relief="solid",
        bd=1,
        highlightthickness=0,
        cursor="hand2",
        padx=10,
        pady=6,
        command=lambda q=question: ask_question(q)
    ).pack(side="left", padx=(0, 7), pady=(0, 5))


# -------------------- INPUT AREA --------------------

input_outer = tk.Frame(root, bg=BG, padx=22, pady=9)
input_outer.pack(fill="x")

message_entry = tk.Entry(
    input_outer,
    font=("Segoe UI", 11),
    bg=WHITE,
    fg=TEXT,
    insertbackground=DARK_GREEN,
    relief="solid",
    bd=1
)
message_entry.pack(side="left", fill="x", expand=True, ipady=11, padx=(0, 9))
message_entry.bind("<Return>", send_message)

send_button = tk.Button(
    input_outer,
    text="Send ➤",
    font=("Segoe UI", 10, "bold"),
    bg=GREEN,
    fg=WHITE,
    activebackground=DARK_GREEN,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=10,
    command=send_message
)
send_button.pack(side="right")


# -------------------- ECO KNOWLEDGE QUIZ --------------------

QUIZ_QUESTIONS = [
    {
        "question": "Which action helps reduce plastic waste?",
        "options": [
            "Use disposable bags every day",
            "Carry a reusable shopping bag",
            "Throw plastic into rivers",
            "Buy more plastic packaging"
        ],
        "answer": 1,
        "explanation": "Reusable bags reduce the need for single-use plastic bags."
    },
    {
        "question": "Which item can usually be composted?",
        "options": [
            "Plastic bottles",
            "Glass jars",
            "Fruit and vegetable scraps",
            "Metal cans"
        ],
        "answer": 2,
        "explanation": "Many fruit and vegetable scraps can be composted."
    },
    {
        "question": "What is a good way to save electricity?",
        "options": [
            "Leave lights on all day",
            "Keep unused appliances running",
            "Switch off unused lights",
            "Leave the television on overnight"
        ],
        "answer": 2,
        "explanation": "Switching off unused lights helps reduce electricity use."
    },
    {
        "question": "Which action helps conserve water?",
        "options": [
            "Leave taps running",
            "Repair leaking taps",
            "Wash one item at a time under running water",
            "Ignore water leaks"
        ],
        "answer": 1,
        "explanation": "Repairing leaks prevents unnecessary water loss."
    },
    {
        "question": "What do the three Rs stand for?",
        "options": [
            "Read, Rest, Repeat",
            "Run, Return, Repair",
            "Reduce, Reuse, Recycle",
            "Remove, Replace, Refill"
        ],
        "answer": 2,
        "explanation": "Reduce, Reuse, Recycle are the three Rs of waste management."
    }
]

quiz_reward_claimed = False


def start_quiz():
    quiz_window = tk.Toplevel(root)
    quiz_window.title("EcoBot | Eco Knowledge Quiz")
    quiz_window.geometry("620x480")
    quiz_window.minsize(540, 440)
    quiz_window.configure(bg=BG)

    question_index = 0
    score = 0
    answered = False
    selected_answer = tk.IntVar(value=-1)

    title_label = tk.Label(
        quiz_window,
        text="🌿 Eco Knowledge Quiz",
        font=("Segoe UI", 19, "bold"),
        bg=BG,
        fg=DARK_GREEN
    )
    title_label.pack(pady=(20, 5))

    progress_label = tk.Label(
        quiz_window,
        text="",
        font=("Segoe UI", 10),
        bg=BG,
        fg=MUTED
    )
    progress_label.pack(pady=5)

    question_label = tk.Label(
        quiz_window,
        text="",
        font=("Segoe UI", 12, "bold"),
        bg=BG,
        fg=TEXT,
        wraplength=550,
        justify="left"
    )
    question_label.pack(fill="x", padx=25, pady=15)

    options_frame = tk.Frame(quiz_window, bg=BG)
    options_frame.pack(fill="x", padx=25)

    feedback_label = tk.Label(
        quiz_window,
        text="",
        font=("Segoe UI", 10),
        bg=BG,
        fg=DARK_GREEN,
        wraplength=550,
        justify="left"
    )
    feedback_label.pack(fill="x", padx=25, pady=12)

    button_frame = tk.Frame(quiz_window, bg=BG)
    button_frame.pack(pady=10)

    next_button = tk.Button(
        button_frame,
        text="Check Answer",
        font=("Segoe UI", 10, "bold"),
        bg=GREEN,
        fg=WHITE,
        activebackground=DARK_GREEN,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=20,
        pady=9
    )
    next_button.pack()

    option_buttons = []

    def show_question():
        nonlocal answered

        answered = False
        selected_answer.set(-1)
        feedback_label.config(text="")
        next_button.config(text="Check Answer")

        for widget in options_frame.winfo_children():
            widget.destroy()

        option_buttons.clear()

        if question_index >= len(QUIZ_QUESTIONS):
            show_results()
            return

        question = QUIZ_QUESTIONS[question_index]

        progress_label.config(
            text=f"Question {question_index + 1} of {len(QUIZ_QUESTIONS)}"
        )

        question_label.config(text=question["question"])

        for i, option in enumerate(question["options"]):
            radio = tk.Radiobutton(
                options_frame,
                text=option,
                variable=selected_answer,
                value=i,
                font=("Segoe UI", 10),
                bg=BG,
                fg=TEXT,
                activebackground=BG,
                selectcolor=LIGHT_GREEN,
                anchor="w",
                justify="left",
                wraplength=520,
                padx=8,
                pady=6
            )
            radio.pack(fill="x", anchor="w")
            option_buttons.append(radio)

    def handle_answer():
        nonlocal question_index, score, answered

        if question_index >= len(QUIZ_QUESTIONS):
            quiz_window.destroy()
            return

        if not answered:
            choice = selected_answer.get()

            if choice == -1:
                feedback_label.config(
                    text="Please select an answer first.",
                    fg="#A65A20"
                )
                return

            question = QUIZ_QUESTIONS[question_index]
            correct = choice == question["answer"]

            if correct:
                score += 1
                feedback_label.config(
                    text="✓ Correct! " + question["explanation"],
                    fg=DARK_GREEN
                )
            else:
                correct_answer = question["options"][question["answer"]]
                feedback_label.config(
                    text=(
                        "Not quite. Correct answer: "
                        + correct_answer
                        + "\n"
                        + question["explanation"]
                    ),
                    fg="#A65A20"
                )

            answered = True
            next_button.config(
                text="See Results"
                if question_index == len(QUIZ_QUESTIONS) - 1
                else "Next Question"
            )

        else:
            question_index += 1
            show_question()

    def show_results():
        nonlocal score
        global points, quiz_reward_claimed

        for widget in options_frame.winfo_children():
            widget.destroy()

        question_label.config(
            text=f"Quiz completed! You scored {score} out of "
                 f"{len(QUIZ_QUESTIONS)}."
        )

        progress_label.config(text="🌍 Great job learning about the planet!")

        if not quiz_reward_claimed:
            earned_points = score * 2
            points += earned_points
            quiz_reward_claimed = True
            points_label.config(text=f"🌟 {points} Green Points")

            reward_text = (
                f"You earned {earned_points} Green Points!\n"
                "You can earn quiz points once per app session."
            )
        else:
            reward_text = (
                "Your quiz reward was already claimed this session.\n"
                "You can play again to practise!"
            )

        feedback_label.config(
            text=reward_text,
            fg=DARK_GREEN
        )

        next_button.config(text="Close Quiz")
        next_button.config(command=quiz_window.destroy)

    next_button.config(command=handle_answer)

    show_question()



# -------------------- BOTTOM ACTIONS --------------------

actions = tk.Frame(root, bg=BG, padx=22, pady=0)
actions.pack(fill="x")

def get_challenge():
    global current_challenge

    available = [
        challenge for challenge in CHALLENGES
        if challenge not in completed_challenges
    ]

    if not available:
        add_message(
            "🌿 EcoBot",
            "Amazing work! You've completed every challenge in this list. "
            "You've earned all available challenge points. 🌍"
        )
        return

    current_challenge = random.choice(available)

    add_message(
        "🌱 DAILY ECO CHALLENGE",
        current_challenge
        + "\n\nComplete this action, then click "
          "'Mark Challenge Complete' to earn 10 Green Points."
    )


def complete_challenge():
    global points, current_challenge

    if current_challenge is None:
        add_message(
            "🌿 EcoBot",
            "Get a daily challenge first, then mark it complete. 🌱"
        )
        return

    if current_challenge in completed_challenges:
        add_message(
            "🌿 EcoBot",
            "You've already earned points for this challenge. "
            "Choose another one! 🌱"
        )
        return

    completed_challenges.add(current_challenge)
    points += 10
    points_label.config(text=f"🌟 {points} Green Points")

    add_message(
        "🌿 EcoBot",
        f"Well done! You've earned 10 Green Points. 🌟\n"
        f"Your total is now {points} points."
    )

    current_challenge = None



tk.Button(
    actions,
    text="🧠 Take Eco Quiz",
    font=("Segoe UI", 10, "bold"),
    bg=WHITE,
    fg=DARK_GREEN,
    activebackground=LIGHT_GREEN,
    relief="solid",
    bd=1,
    cursor="hand2",
    padx=12,
    pady=9,
    command=start_quiz
).pack(side="left", padx=8)


tk.Button(
    actions,
    text="✓ Mark Challenge Complete",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=DARK_GREEN,
    activebackground=LIGHT_GREEN,
    relief="solid",
    bd=1,
    cursor="hand2",
    padx=10,
    pady=8,
    command=complete_challenge
).pack(side="left", padx=8)

tk.Button(
    actions,
    text="Help & Topics",
    font=("Segoe UI", 9),
    bg=BG,
    fg=DARK_GREEN,
    activebackground=LIGHT_GREEN,
    relief="flat",
    cursor="hand2",
    padx=8,
    pady=8,
    command=lambda: ask_question("help")
).pack(side="right")

tk.Button(
    actions,
    text="Clear Chat",
    font=("Segoe UI", 9),
    bg=BG,
    fg=MUTED,
    activebackground=LIGHT_GREEN,
    relief="flat",
    cursor="hand2",
    padx=8,
    pady=8,
    command=clear_chat
).pack(side="right")


# -------------------- START APPLICATION --------------------

add_message(
    "🌿 EcoBot",
    "Hello! Welcome to EcoBot. 🌍\n\n"
    "I'm here to help you make eco-friendly choices. "
    "Ask me about recycling, waste sorting, saving water, "
    "saving electricity, or sustainable living.\n\n"
    "Try one of the quick questions below to get started!"
)

message_entry.focus_set()
root.mainloop()
