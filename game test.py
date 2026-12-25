import tkinter as tk
import ctypes
import random

ctypes.windll.shcore.SetProcessDpiAwareness(1)

window = tk.Tk()
window.title("Canvas Arena")

window.configure(bg="black")

rawspeed = 10000
speed = rawspeed/100
pad_speed = 30
multi = 1.2
min_multi = 1.0
ease = (random.randrange(5, 15))/100
score = 0
hscore = 0

def upspeed():
    global speed_x
    global speed_y
    global rawspeed
    global speed
    global multi
    multi -= (multi - min_multi) * ease
    speed_x = speed_x * multi
    speed_y = speed_y * multi
    rawspeed = rawspeed * multi
    speed = (round(rawspeed)/100)
    counter.config(text=f"Speed: {speed}")

def downspeed():
    global speed_x
    global speed_y
    global rawspeed
    global speed
    speed_x = speed_x / 1.1
    speed_y = speed_y / 1.1
    rawspeed = rawspeed / 1.1
    speed = (round(rawspeed)/100)
    counter.config(text=f"Speed: {speed}")

def game_over():
    global speed_x
    global speed_y
    global rawspeed
    global speed
    speed_x = 0
    speed_y = 0
    rawspeed = 0
    speed = 0

def restart():
    global speed_x
    global speed_y
    global rawspeed
    global speed
    global pad_speed
    global multi
    global min_multi
    global ease
    global score
    
    canvas.coords(ball, 460, 300, 540, 380)
    speed_x = 4
    speed_y = 3
    restart_btn.config(text="Restart")
    rawspeed = 10000
    speed = rawspeed/100
    pad_speed = 30
    multi = 1.2
    min_multi = 1.0
    ease = (random.randrange(5, 15))/100
    score = 0

    counter.config(text=f"Speed: {speed}")
    scorer.config(text=f"Score: {score}")
    

def move_left(event=None):
    if canvas.coords(paddle)[0] > 0:
        canvas.move(paddle, -pad_speed, 0)

def move_right(event=None):
    if canvas.coords(paddle)[2] < 1000:
        canvas.move(paddle, pad_speed, 0)

def score_up():
    global score
    score += round(speed/10)

window.bind("<a>", move_left)
window.bind("<d>", move_right)

hscorer = tk.Label(window, text=f"High Score: {hscore}", font=("Segoe UI", 20), fg="white", bg="black")
hscorer.pack(pady=20)

canvas = tk.Canvas(window, width=1000, height=700, bg="#1e1e2e", highlightthickness=0)
canvas.pack()

spframe = tk.Frame(window, bg="black")
spframe.pack(pady=5)

speed_up = tk.Button(spframe, text="Speed Up", font=("Segoe UI", 16), fg="white", bg="black", command=upspeed)
speed_up.pack(padx=20, side="left")

speed_down = tk.Button(spframe, text="Speed Down", font=("Segoe UI", 16), fg="white", bg="black", command=downspeed)
speed_down.pack(side="left")

restart_btn = tk.Button(spframe, text="Restart", font=("Segoe UI", 16), command=restart, fg="white", bg="black")
restart_btn.pack(padx=20, side="left")

frame = tk.Frame(window, bg="black")
frame.pack(pady=5)

counter = tk.Label(frame, text=f"Speed: {speed}", font=("Segoe UI", 16), fg="white", bg="black")
counter.pack(padx=20, side="left")

scorer = tk.Label(frame, text=f"Score: {score}", font=("Segoe UI", 16), fg="white", bg="black")
scorer.pack(side="left")

ball = canvas.create_oval(460, 300, 540, 380, fill="#89b4fa", outline="")
speed_x = 4
speed_y = 3

paddle = canvas.create_rectangle(350, 655, 650, 660, fill="#a6e3a1", outline="")

def game_loop():
    global speed_x
    global speed_y
    global hscore
    canvas.move(ball, speed_x, speed_y)
    pos = canvas.coords(ball)

    if pos[2] >= 1000 or pos[0] <= 0:
        speed_x = -speed_x

    if pos[3] >= 800 or pos[1] <= 0:
        speed_y = -speed_y

        if pos[3] >= 800:
            game_over()
            restart_btn.config(text="Game Over! Restart?")

    if score >= hscore:
        hscore = score
        hscorer.config(text=f"High Score: {hscore}")
            
    window.after(16, game_loop)

    p_pos = canvas.coords(paddle)
    if pos[3] >= p_pos[1] and pos[1] <= p_pos[3] and pos[2] >= p_pos[0] and pos[0] <= p_pos[2]:
        global pad_speed
        speed_y = -abs(speed_y)
        upspeed()
        score_up()
        pad_speed = pad_speed * multi
        scorer.config(text=f"Score: {score}")



game_loop()
window.mainloop()
