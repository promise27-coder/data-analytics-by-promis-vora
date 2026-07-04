import random
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- WINDOW ---------------- #

app = ctk.CTk()
app.title("🐍 Snake Gun Water")
app.geometry("600x500")
app.resizable(False, False)

# ---------------- SCORE ---------------- #

user_score = 0
computer_score = 0
tie_score = 0

choices = ["S", "G", "W"]

names = {
    "S": "🐍 Snake",
    "G": "🔫 Gun",
    "W": "💧 Water"
}


# ---------------- GAME LOGIC ---------------- #

def winner(comp, user):

    if comp == user:
        return None

    if (comp == "S" and user == "G") or \
       (comp == "G" and user == "W") or \
       (comp == "W" and user == "S"):
        return True

    return False


# ---------------- PLAY ---------------- #

def play(user):

    global user_score
    global computer_score
    global tie_score

    comp = random.choice(choices)

    computer_label.configure(text=f"Computer : {names[comp]}")
    user_label.configure(text=f"You : {names[user]}")

    result = winner(comp, user)

    if result is None:
        tie_score += 1
        result_label.configure(
            text="🤝 It's a Tie!",
            text_color="yellow"
        )

    elif result:

        user_score += 1

        result_label.configure(
            text="🎉 You Win!",
            text_color="green"
        )

    else:

        computer_score += 1

        result_label.configure(
            text="💀 Computer Wins!",
            text_color="red"
        )

    score.configure(
        text=f"👤 You : {user_score}     🤖 Computer : {computer_score}     🤝 Tie : {tie_score}"
    )


# ---------------- RESET ---------------- #

def reset():

    global user_score
    global computer_score
    global tie_score

    user_score = 0
    computer_score = 0
    tie_score = 0

    computer_label.configure(text="Computer : ❓")
    user_label.configure(text="You : ❓")
    result_label.configure(text="")
    score.configure(
        text="👤 You : 0     🤖 Computer : 0     🤝 Tie : 0"
    )


# ---------------- UI ---------------- #

title = ctk.CTkLabel(
    app,
    text="🐍 SNAKE • GUN • WATER",
    font=("Arial",28,"bold")
)

title.pack(pady=20)

computer_label = ctk.CTkLabel(
    app,
    text="Computer : ❓",
    font=("Arial",20)
)

computer_label.pack(pady=10)

user_label = ctk.CTkLabel(
    app,
    text="You : ❓",
    font=("Arial",20)
)

user_label.pack()

result_label = ctk.CTkLabel(
    app,
    text="",
    font=("Arial",25,"bold")
)

result_label.pack(pady=20)

frame = ctk.CTkFrame(app)

frame.pack(pady=20)

snake = ctk.CTkButton(
    frame,
    text="🐍 Snake",
    width=140,
    command=lambda: play("S")
)

snake.grid(row=0,column=0,padx=10,pady=10)

gun = ctk.CTkButton(
    frame,
    text="🔫 Gun",
    width=140,
    command=lambda: play("G")
)

gun.grid(row=0,column=1,padx=10,pady=10)

water = ctk.CTkButton(
    frame,
    text="💧 Water",
    width=140,
    command=lambda: play("W")
)

water.grid(row=0,column=2,padx=10,pady=10)

score = ctk.CTkLabel(
    app,
    text="👤 You : 0     🤖 Computer : 0     🤝 Tie : 0",
    font=("Arial",18)
)

score.pack(pady=20)

reset_btn = ctk.CTkButton(
    app,
    text="🔄 Reset Score",
    command=reset
)

reset_btn.pack(pady=10)

exit_btn = ctk.CTkButton(
    app,
    text="❌ Exit",
    fg_color="red",
    hover_color="#990000",
    command=app.destroy
)

exit_btn.pack(pady=10)

app.mainloop()