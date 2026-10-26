
import tkinter as tk
import random

# =========================================================
# ECOBOT - OFFLINE CHATBOT AND ECO QUIZ
# Python 3.14 + Tkinter
# =========================================================

# -------------------- THEME --------------------

BG = "#F5F5EB" 
WHITE = "#FFFFFF"         # Cream background
CARD = "#FFFFFF"        # White cards
FOREST = "#245640"      # Forest green
GREEN = "#3F7958"       # Main green
SAGE = "#DDE9D8"        # Sage green
PALE_GREEN = "#EDF4E9"
USER_BUBBLE = "#D5E8D1"
TEXT = "#26382C"
MUTED = "#788578"
BORDER = "#DCE4D7"
CORRECT = "#D7EED7"
WRONG = "#F7DEDA"
GOLD = "#E8B85C"

FONT = "Arial"

# -------------------- CHATBOT KNOWLEDGE --------------------

RESPONSES = {
    "hello": (
        "Hello! Welcome to EcoBot! 🌿\n\n"
        "I'm your eco-friendly living assistant. Ask me about recycling, "
        "saving water, electricity, composting, and sustainable living."
    ),
    "plastic": (
        "♻️ PLASTIC RECYCLING\n\n"
        "• Check whether your local collection service accepts the item.\n"
        "• Empty and rinse accepted containers.\n"
        "• Avoid mixing recyclables with food waste.\n"
        "• Choose reusable alternatives when practical.\n\n"
        "Remember: recycling rules vary by location."
    ),
    "paper": (
        "📄 PAPER AND CARDBOARD\n\n"
        "• Keep recyclable paper dry and clean.\n"
        "• Flatten cardboard boxes.\n"
        "• Keep greasy or food-soiled paper separate unless your local "
        "service accepts it."
    ),
    "water": (
        "💧 WAYS TO SAVE WATER\n\n"
        "• Turn off taps when you don't need running water.\n"
        "• Repair leaking taps.\n"
        "• Take shorter showers where applicable.\n"
        "• Water plants when evaporation is lower.\n"
        "• Reuse suitable water for plants when safe."
    ),
    "energy": (
        "⚡ SAVE ELECTRICITY\n\n"
        "• Switch off unused lights and appliances.\n"
        "• Use energy-efficient LED bulbs.\n"
        "• Make use of natural light when possible.\n"
        "• Choose energy-efficient appliances when replacing old ones."
    ),
    "compost": (
        "🍃 COMPOSTING\n\n"
        "Fruit and vegetable scraps can often be composted.\n\n"
        "• Mix suitable food scraps with dry materials such as leaves.\n"
        "• Keep your compost appropriately aerated.\n"
        "• Follow the rules for your composting system."
    ),
    "food": (
        "🥗 REDUCE FOOD WASTE\n\n"
        "• Plan meals before shopping.\n"
        "• Store food properly.\n"
        "• Use older food first when it is still safe.\n"
        "• Freeze suitable leftovers.\n"
        "• Compost suitable scraps."
    ),
    "transport": (
        "🚲 GREENER TRANSPORT\n\n"
        "• Walk or cycle for suitable short journeys.\n"
        "• Use public transport when practical.\n"
        "• Share journeys when possible.\n"
        "• Combine errands to reduce unnecessary trips."
    ),
    "climate": (
        "🌍 CLIMATE ACTION\n\n"
        "You can help reduce environmental impact by avoiding waste, "
        "saving energy, reducing food waste, and choosing lower-emission "
        "transport where practical.\n\n"
        "Consistent habits are a useful place to start."
    ),
    "recycle": (
        "♻️ THE THREE Rs\n\n"
        "1. REDUCE — Buy only what you need.\n"
        "2. REUSE — Repair, refill, or donate usable items.\n"
        "3. RECYCLE — Separate accepted materials correctly.\n\n"
        "Reducing and reusing are often better than recycling alone."
    ),
    "tip": (
        "🌱 YOUR ECO TIP\n\n"
        "Try carrying a reusable water bottle today, if it is practical "
        "and safe. Small habits can help reduce disposable waste."
    ),
    "help": (
        "🌿 HERE'S WHAT I CAN HELP WITH\n\n"
        "• Plastic and paper recycling\n"
        "• Saving water and electricity\n"
        "• Composting and food waste\n"
        "• Greener transport\n"
        "• Climate action and eco tips\n\n"
        "You can also open the Eco Quiz tab to test your knowledge!"
    ),
}

CHALLENGES = [
    "Carry a reusable water bottle today.",
    "Switch off unused lights in your home.",
    "Avoid one unnecessary single-use plastic item.",
    "Separate recyclable waste correctly.",
    "Take a reusable bag when shopping.",
    "Check whether any taps are leaking.",
    "Plan a meal to help prevent food waste.",
    "Reuse a suitable container instead of discarding it.",
    "Learn about one local plant or animal.",
    "Walk for a short journey if safe and practical.",
]

# -------------------- QUIZ QUESTIONS --------------------
# Each question has a prompt, four options, correct answer index,
# and an explanation shown after the user answers.

QUIZ_QUESTIONS = [
    {
        "question": "Which action is usually best for reducing waste?",
        "options": [
            "Buy more disposable products",
            "Reuse an item when practical",
            "Throw everything into one bin",
            "Replace reusable items daily",
        ],
        "answer": 1,
        "explanation": (
            "Reusing suitable items helps reduce waste and demand "
            "for new materials."
        ),
    },
    {
        "question": "Which item can often be composted?",
        "options": [
            "A glass bottle",
            "A metal can",
            "Fruit and vegetable scraps",
            "A plastic wrapper",
        ],
        "answer": 2,
        "explanation": (
            "Many fruit and vegetable scraps can be composted in "
            "a suitable composting system."
        ),
    },
    {
        "question": "Which habit can help save electricity?",
        "options": [
            "Leaving lights on in empty rooms",
            "Keeping every appliance running",
            "Opening the fridge repeatedly",
            "Switching off unused lights",
        ],
        "answer": 3,
        "explanation": (
            "Switching off unnecessary lighting reduces electricity use."
        ),
    },
    {
        "question": "What should you do before recycling an accepted container?",
        "options": [
            "Empty and rinse it",
            "Fill it with food scraps",
            "Mix it with general waste",
            "Cover it with dirt",
        ],
        "answer": 0,
        "explanation": (
            "Emptying and rinsing accepted containers helps keep "
            "recyclables cleaner. Local collection rules still apply."
        ),
    },
    {
        "question": "Which action can help conserve water?",
        "options": [
            "Leave a tap running",
            "Ignore leaking taps",
            "Repair leaking taps",
            "Wash one item at a time under running water",
        ],
        "answer": 2,
        "explanation": (
            "Repairing leaks prevents water from being wasted."
        ),
    },
    {
        "question": "What do the three Rs stand for?",
        "options": [
            "Read, Rest, Repeat",
            "Reduce, Reuse, Recycle",
            "Remove, Replace, Rebuild",
            "Return, Repair, Refuse",
        ],
        "answer": 1,
        "explanation": (
            "Reduce, Reuse, Recycle is a common framework for "
            "preventing and managing waste."
        ),
    },
    {
        "question": "Which is a lower-waste shopping habit?",
        "options": [
            "Taking a reusable bag",
            "Taking a new disposable bag each time",
            "Buying unnecessary products",
            "Throwing away usable containers",
        ],
        "answer": 0,
        "explanation": (
            "A reusable shopping bag can reduce the need for "
            "single-use bags when used repeatedly."
        ),
    },
    {
        "question": "Which action can help reduce food waste?",
        "options": [
            "Buy food without planning",
            "Throw away all leftovers immediately",
            "Ignore food storage instructions",
            "Plan meals and store food properly",
        ],
        "answer": 3,
        "explanation": (
            "Meal planning and proper storage can help food stay "
            "usable for longer and reduce waste."
        ),
    },
    {
        "question": "Which transport choice may reduce emissions for a suitable short trip?",
        "options": [
            "Drive alone even when walking is practical",
            "Walk or cycle when safe",
            "Make several unnecessary journeys",
            "Keep a vehicle idling unnecessarily",
        ],
        "answer": 1,
        "explanation": (
            "Walking or cycling can avoid vehicle emissions on "
            "suitable short trips."
        ),
    },
    {
        "question": "Why should recycling rules be checked locally?",
        "options": [
            "All materials are accepted everywhere",
            "Every plastic item can be recycled together",
            "Collection services accept different materials",
            "Sorting never matters",
        ],
        "answer": 2,
        "explanation": (
            "Accepted materials and sorting instructions vary between "
            "local recycling services."
        ),
    },
]


# -------------------- CHATBOT RESPONSE FUNCTION --------------------

def get_response(message):
    msg = message.lower().strip()

    if not msg:
        return "Please type a question first. 🌿"

    if any(word in msg for word in ["hello", "hi", "hey", "good morning"]):
        return RESPONSES["hello"]

    if any(word in msg for word in ["help", "topics", "what can you do"]):
        return RESPONSES["help"]

    if any(word in msg for word in ["challenge", "mission"]):
        return "Open the Daily Eco Challenge button to get a mission! 🌱"

    if any(word in msg for word in ["plastic", "polythene"]):
        return RESPONSES["plastic"]

    if any(word in msg for word in ["paper", "cardboard"]):
        return RESPONSES["paper"]

    if any(word in msg for word in ["water", "tap", "shower"]):
        return RESPONSES["water"]

    if any(word in msg for word in ["electricity", "energy", "light", "power"]):
        return RESPONSES["energy"]

    if any(word in msg for word in ["compost", "organic waste"]):
        return RESPONSES["compost"]

    if any(word in msg for word in ["food waste", "leftover", "food scraps"]):
        return RESPONSES["food"]

    if any(word in msg for word in ["transport", "travel", "cycling", "vehicle"]):
        return RESPONSES["transport"]

    if any(word in msg for word in ["climate", "global warming", "planet"]):
        return RESPONSES["climate"]

    if any(word in msg for word in ["recycle", "recycling", "reuse", "reduce"]):
        return RESPONSES["recycle"]

    if any(word in msg for word in ["tip", "advice", "suggestion"]):
        return RESPONSES["tip"]

    return (
        "I'm still learning about that topic. 🌱\n\n"
        "Try asking about recycling, water, electricity, composting, "
        "food waste, transport, or climate action.\n\n"
        "Type 'help' to see my supported topics."
    )


# -------------------- MAIN WINDOW --------------------

root = tk.Tk()
root.title("EcoBot | Greener Living Assistant")
root.geometry("850x750")
root.minsize(700, 600)
root.configure(bg=BG)

points = 0
completed_challenges = set()
current_challenge = None

current_question = 0
quiz_score = 0
quiz_answered = False
quiz_order = list(range(len(QUIZ_QUESTIONS)))
random.shuffle(quiz_order)

# -------------------- HEADER --------------------

header = tk.Frame(root, bg=FOREST, padx=12, pady=7)
header.pack(fill="x")

header_left = tk.Frame(header, bg=FOREST)
header_left.pack(side="left")

tk.Label(
    header_left,
    text="🌿 EcoBot",
    font=(FONT, 23, "bold"),
    bg=FOREST,
    fg=WHITE,
).pack(anchor="w")

tk.Label(
    header_left,
    text="YOUR FRIENDLY GUIDE TO GREENER LIVING",
    font=(FONT, 9),
    bg=FOREST,
    fg="#D9E8D8",
).pack(anchor="w", pady=(3, 0))

points_label = tk.Label(
    header,
    text="✦  0 Green Points",
    font=(FONT, 11, "bold"),
    bg=SAGE,
    fg=FOREST,
    padx=13,
    pady=9,
)
points_label.pack(side="right")


def refresh_points():
    points_label.config(text=f"✦  {points} Green Points")


# -------------------- NAVIGATION --------------------

nav = tk.Frame(root, bg=BG, padx=12, pady=6)
nav.pack(fill="x")

chat_nav = tk.Button(
    nav,
    text="💬  Chat Assistant",
    font=(FONT, 10, "bold"),
    bg=FOREST,
    fg=WHITE,
    activebackground=GREEN,
    activeforeground=WHITE,
    relief="flat",
    padx=16,
    pady=9,
    cursor="hand2",
)
chat_nav.pack(side="left", padx=(0, 8))

quiz_nav = tk.Button(
    nav,
    text="🧠  Eco Quiz",
    font=(FONT, 10, "bold"),
    bg=SAGE,
    fg=FOREST,
    activebackground=PALE_GREEN,
    relief="flat",
    padx=16,
    pady=9,
    cursor="hand2",
)
quiz_nav.pack(side="left")


# -------------------- MAIN CONTENT AREA --------------------

content = tk.Frame(root, bg=BG)
content.pack(fill="both", expand=True, padx=22, pady=(0, 15))

chat_page = tk.Frame(content, bg=BG)
quiz_page = tk.Frame(content, bg=BG)


def show_page(page_name):
    chat_page.pack_forget()
    quiz_page.pack_forget()

    if page_name == "chat":
        chat_page.pack(fill="both", expand=True)
        chat_nav.config(bg=FOREST, fg=WHITE)
        quiz_nav.config(bg=SAGE, fg=FOREST)
    else:
        quiz_page.pack(fill="both", expand=True)
        quiz_nav.config(bg=FOREST, fg=WHITE)
        chat_nav.config(bg=SAGE, fg=FOREST)


chat_nav.config(command=lambda: show_page("chat"))
quiz_nav.config(command=lambda: show_page("quiz"))


# =========================================================
# CHAT PAGE
# =========================================================

chat_title = tk.Frame(chat_page, bg=BG)
chat_title.pack(fill="x", pady=(0, 10))

tk.Label(
    chat_title,
    text="Let's make greener choices.",
    font=(FONT, 16, "bold"),
    bg=BG,
    fg=TEXT,
).pack(anchor="w")

tk.Label(
    chat_title,
    text="Ask a question or choose a suggestion below.",
    font=(FONT, 10),
    bg=BG,
    fg=MUTED,
).pack(anchor="w", pady=(3, 0))

chat_card = tk.Frame(
    chat_page,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1,
)
chat_card.pack(fill="both", expand=True)

canvas = tk.Canvas(chat_card, bg=CARD, highlightthickness=0)
scrollbar = tk.Scrollbar(
    chat_card, orient="vertical", command=canvas.yview
)
chat_frame = tk.Frame(canvas, bg=CARD)

chat_window = canvas.create_window(
    (0, 0), window=chat_frame, anchor="nw"
)

canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left", fill="both", expand=True, padx=(7, 0), pady=7)
scrollbar.pack(side="right", fill="y")


def update_scroll_region(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))


def resize_chat_frame(event):
    canvas.itemconfigure(chat_window, width=event.width)


chat_frame.bind("<Configure>", update_scroll_region)
canvas.bind("<Configure>", resize_chat_frame)


def add_message(sender, message, is_user=False):
    row = tk.Frame(chat_frame, bg=CARD)
    row.pack(fill="x", padx=12, pady=7)

    bubble_color = USER_BUBBLE if is_user else PALE_GREEN
    bubble = tk.Frame(row, bg=bubble_color, padx=13, pady=10)

    if is_user:
        bubble.pack(side="right", anchor="e", padx=(70, 0))
    else:
        bubble.pack(side="left", anchor="w", padx=(0, 70))

    tk.Label(
        bubble,
        text=sender,
        font=(FONT, 9, "bold"),
        bg=bubble_color,
        fg=FOREST,
    ).pack(anchor="w")

    tk.Label(
        bubble,
        text=message,
        font=(FONT, 10),
        bg=bubble_color,
        fg=TEXT,
        justify="left",
        anchor="w",
        wraplength=600,
    ).pack(anchor="w", pady=(4, 0))

    canvas.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    canvas.yview_moveto(1.0)


def send_message(event=None):
    message = message_entry.get().strip()

    if not message:
        return "break"

    message_entry.delete(0, tk.END)
    add_message("You", message, is_user=True)
    add_message("🌿 EcoBot", get_response(message))
    message_entry.focus_set()

    return "break"


def ask_question(question):
    message_entry.delete(0, tk.END)
    message_entry.insert(0, question)
    send_message()


def clear_chat():
    for widget in chat_frame.winfo_children():
        widget.destroy()

    add_message(
        "🌿 EcoBot",
        "Fresh start! What would you like to learn about today?",
    )


# Suggested questions
suggestion_label = tk.Label(
    chat_page,
    text="QUICK QUESTIONS",
    font=(FONT, 9, "bold"),
    bg=BG,
    fg=MUTED,
)
suggestion_label.pack(anchor="w", pady=(11, 5))

suggestions = tk.Frame(chat_page, bg=BG)
suggestions.pack(fill="x")

for label, question in [
    ("♻ Plastic", "How do I recycle plastic?"),
    ("💧 Save water", "How can I save water?"),
    ("⚡ Energy", "How do I save electricity?"),
    ("🌱 Eco tip", "Give me an eco tip"),
]:
    tk.Button(
        suggestions,
        text=label,
        font=(FONT, 9),
        bg=CARD,
        fg=FOREST,
        activebackground=SAGE,
        relief="solid",
        bd=1,
        highlightthickness=0,
        cursor="hand2",
        padx=10,
        pady=6,
        command=lambda q=question: ask_question(q),
    ).pack(side="left", padx=(0, 7), pady=(0, 4))

# Message input
input_row = tk.Frame(chat_page, bg=BG)
input_row.pack(fill="x", pady=(9, 0))

message_entry = tk.Entry(
    input_row,
    font=(FONT, 11),
    bg=CARD,
    fg=TEXT,
    insertbackground=FOREST,
    relief="solid",
    bd=1,
)
message_entry.pack(side="left", fill="x", expand=True, ipady=11, padx=(0, 8))
message_entry.bind("<Return>", send_message)

tk.Button(
    input_row,
    text="Send ➤",
    font=(FONT, 10, "bold"),
    bg=GREEN,
    fg=WHITE,
    activebackground=FOREST,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=10,
    command=send_message,
).pack(side="right")

# Bottom actions
bottom_actions = tk.Frame(chat_page, bg=BG)
bottom_actions.pack(fill="x", pady=(8, 0))


def get_challenge():
    global current_challenge

    available = [
        challenge for challenge in CHALLENGES
        if challenge not in completed_challenges
    ]

    if not available:
        add_message(
            "🌿 EcoBot",
            "You've completed every challenge in this list. Amazing work!",
        )
        return

    current_challenge = random.choice(available)
    add_message(
        "🌱 Daily Eco Challenge",
        current_challenge
        + "\n\nWhen you have completed it, click "
          "'Mark Complete' to earn 10 Green Points.",
    )


def complete_challenge():
    global points, current_challenge

    if current_challenge is None:
        add_message(
            "🌿 EcoBot",
            "Choose a Daily Eco Challenge first.",
        )
        return

    completed_challenges.add(current_challenge)
    current_challenge = None
    points += 10
    refresh_points()

    add_message(
        "🌿 EcoBot",
        f"Well done! You earned 10 Green Points.\n"
        f"Your total is {points} points.",
    )


tk.Button(
    bottom_actions,
    text="🌱 Daily Challenge",
    font=(FONT, 9, "bold"),
    bg=SAGE,
    fg=FOREST,
    relief="flat",
    cursor="hand2",
    padx=10,
    pady=7,
    command=get_challenge,
).pack(side="left", padx=(0, 7))

tk.Button(
    bottom_actions,
    text="✓ Mark Complete",
    font=(FONT, 9, "bold"),
    bg=CARD,
    fg=FOREST,
    relief="solid",
    bd=1,
    cursor="hand2",
    padx=10,
    pady=6,
    command=complete_challenge,
).pack(side="left", padx=(0, 7))

tk.Button(
    bottom_actions,
    text="Clear Chat",
    font=(FONT, 9),
    bg=BG,
    fg=MUTED,
    relief="flat",
    cursor="hand2",
    padx=8,
    pady=7,
    command=clear_chat,
).pack(side="right")


# =========================================================
# QUIZ PAGE
# =========================================================

quiz_header = tk.Frame(quiz_page, bg=BG)
quiz_header.pack(fill="x", pady=(0, 12))

tk.Label(
    quiz_header,
    text="Eco Knowledge Challenge",
    font=(FONT, 18, "bold"),
    bg=BG,
    fg=TEXT,
).pack(anchor="w")

tk.Label(
    quiz_header,
    text="Test your knowledge of sustainable living and earn points.",
    font=(FONT, 10),
    bg=BG,
    fg=MUTED,
).pack(anchor="w", pady=(4, 0))

quiz_card = tk.Frame(
    quiz_page,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1,
    padx=24,
    pady=22,
)
quiz_card.pack(fill="both", expand=True)

quiz_progress = tk.Label(
    quiz_card,
    text="QUESTION 1 OF 10",
    font=(FONT, 9, "bold"),
    bg=CARD,
    fg=GREEN,
)
quiz_progress.pack(anchor="w")

quiz_score_label = tk.Label(
    quiz_card,
    text="Score: 0 / 10",
    font=(FONT, 10, "bold"),
    bg=CARD,
    fg=FOREST,
)
quiz_score_label.pack(anchor="e", pady=(0, 10))

progress_track = tk.Frame(quiz_card, bg=SAGE, height=7)
progress_track.pack(fill="x", pady=(0, 23))
progress_track.pack_propagate(False)

progress_fill = tk.Frame(progress_track, bg=GREEN, width=0)
progress_fill.place(x=0, y=0, relheight=1, relwidth=0)

quiz_question_label = tk.Label(
    quiz_card,
    text="",
    font=(FONT, 15, "bold"),
    bg=CARD,
    fg=TEXT,
    wraplength=700,
    justify="left",
    anchor="w",
)
quiz_question_label.pack(fill="x", pady=(0, 18))

option_buttons = []

for i in range(4):
    option_button = tk.Button(
        quiz_card,
        text="",
        font=(FONT, 10),
        bg=PALE_GREEN,
        fg=TEXT,
        activebackground=SAGE,
        activeforeground=FOREST,
        relief="flat",
        anchor="w",
        justify="left",
        wraplength=680,
        padx=14,
        pady=12,
        cursor="hand2",
        command=lambda index=i: choose_answer(index),
    )
    option_button.pack(fill="x", pady=5)
    option_buttons.append(option_button)

feedback_label = tk.Label(
    quiz_card,
    text="",
    font=(FONT, 10),
    bg=CARD,
    fg=TEXT,
    justify="left",
    anchor="w",
    wraplength=700,
)
feedback_label.pack(fill="x", pady=(13, 5))

quiz_bottom = tk.Frame(quiz_card, bg=CARD)
quiz_bottom.pack(fill="x", pady=(10, 0))

quiz_action_button = tk.Button(
    quiz_bottom,
    text="Next Question →",
    font=(FONT, 10, "bold"),
    bg=FOREST,
    fg=WHITE,
    activebackground=GREEN,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=16,
    pady=10,
    command=lambda: next_question(),
)
quiz_action_button.pack(side="right")

restart_button = tk.Button(
    quiz_bottom,
    text="↻ Restart Quiz",
    font=(FONT, 10),
    bg=SAGE,
    fg=FOREST,
    activebackground=PALE_GREEN,
    relief="flat",
    cursor="hand2",
    padx=12,
    pady=10,
    command=lambda: restart_quiz(),
)
restart_button.pack(side="left")


def update_progress():
    total = len(quiz_order)
    completed = current_question

    quiz_progress.config(
        text=f"QUESTION {min(completed + 1, total)} OF {total}"
        if completed < total
        else f"QUIZ COMPLETE — {total} QUESTIONS"
    )

    fraction = completed / total if total else 0
    progress_fill.place(relwidth=fraction)


def display_question():
    global quiz_answered

    quiz_answered = False
    total = len(quiz_order)

    if current_question >= total:
        display_results()
        return

    question_data = QUIZ_QUESTIONS[quiz_order[current_question]]

    quiz_progress.config(
        text=f"QUESTION {current_question + 1} OF {total}"
    )
    quiz_score_label.config(text=f"Score: {quiz_score} / {total}")

    fraction = current_question / total
    progress_fill.place(relwidth=fraction)

    quiz_question_label.config(text=question_data["question"])
    feedback_label.config(text="", fg=TEXT)

    for i, button in enumerate(option_buttons):
        button.config(
            text=f"   {chr(65 + i)}.  {question_data['options'][i]}",
            state="normal",
            bg=PALE_GREEN,
            fg=TEXT,
        )

    quiz_action_button.config(
        text="Next Question →",
        state="disabled",
    )


def choose_answer(index):
    global quiz_score, quiz_answered, points

    if quiz_answered or current_question >= len(quiz_order):
        return

    quiz_answered = True

    question_data = QUIZ_QUESTIONS[quiz_order[current_question]]
    correct_index = question_data["answer"]

    for button in option_buttons:
        button.config(state="disabled")

    option_buttons[correct_index].config(
        bg=CORRECT,
        fg=FOREST,
    )

    if index == correct_index:
        quiz_score += 1
        points += 5
        refresh_points()

        feedback_label.config(
            text="✓ Correct! +5 Green Points\n"
                 + question_data["explanation"],
            fg=FOREST,
        )
    else:
        option_buttons[index].config(
            bg=WRONG,
            fg="#873D35",
        )

        feedback_label.config(
            text="Not quite. The highlighted option is correct.\n"
                 + question_data["explanation"],
            fg="#873D35",
        )

    quiz_score_label.config(
        text=f"Score: {quiz_score} / {len(quiz_order)}"
    )

    quiz_action_button.config(state="normal")

    if current_question == len(quiz_order) - 1:
        quiz_action_button.config(text="View Results →")


def next_question():
    global current_question

    if current_question >= len(quiz_order):
        restart_quiz()
        return

    if not quiz_answered:
        feedback_label.config(
            text="Choose an answer before continuing.",
            fg=MUTED,
        )
        return

    current_question += 1
    display_question()


def display_results():
    total = len(quiz_order)
    percentage = round((quiz_score / total) * 100) if total else 0

    quiz_progress.config(text="QUIZ COMPLETED")
    progress_fill.place(relwidth=1)

    quiz_question_label.config(
        text="🌿 Great job completing the Eco Quiz!"
    )

    for button in option_buttons:
        button.pack_forget()

    quiz_score_label.config(
        text=f"Final score: {quiz_score} / {total}  ({percentage}%)"
    )

    if percentage == 100:
        message = "Perfect score! You're an Eco Champion! 🌍"
    elif percentage >= 70:
        message = "Excellent work! You know a lot about greener living."
    elif percentage >= 40:
        message = "Good effort! Keep learning and growing."
    else:
        message = "Keep practising! Every new eco-friendly fact helps."

    feedback_label.config(
        text=message
        + "\n\nRestart the quiz to try again with a new question order.",
        fg=FOREST,
    )

    quiz_action_button.config(
        text="Restart Quiz",
        state="normal",
        command=lambda: restart_quiz(),
    )


def restart_quiz():
    global current_question, quiz_score, quiz_answered, quiz_order

    current_question = 0
    quiz_score = 0
    quiz_answered = False

    quiz_order = list(range(len(QUIZ_QUESTIONS)))
    random.shuffle(quiz_order)

    for button in option_buttons:
        button.pack(fill="x", pady=5)

    quiz_action_button.config(
        text="Next Question →",
        command=next_question,
    )

    display_question()


# -------------------- INITIALIZE APP --------------------

add_message(
    "🌿 EcoBot",
    "Welcome! I'm here to help you make greener choices.\n\n"
    "Ask me about recycling, saving water, electricity, composting, "
    "or sustainable living.\n\n"
    "You can also select the Eco Quiz tab to test your knowledge!",
)

display_question()
show_page("chat")
message_entry.focus_set()

root.mainloop()
