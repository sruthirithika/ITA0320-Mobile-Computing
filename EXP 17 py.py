
# Graphical representation using Tkinter
import Tkinter as tk

# Prepare graph data
N_values = valid
SI_values = []
channels_values = []

for N in N_values:
    Q = math.sqrt(3 * N)
    k = S // N
    si = (Q ** n) / 6

    SI_values.append(10 * math.log10(si))
    channels_values.append(k)

# Create window
root = tk.Tk()
root.title("Experiment 17 - Frequency Reuse Analysis")
root.geometry("950x450")

canvas = tk.Canvas(root, width=950, height=450, bg="white")
canvas.pack()

# Graph positions
top = 75
bottom = 310

# Function to draw grid
def draw_grid(left, right, maximum, step, ylabel):

    for value in range(0, maximum + 1, step):
        y = bottom - (value / float(maximum)) * (bottom - top)

        canvas.create_line(left, y, right, y,
                           fill="lightgray")

        canvas.create_text(left - 25, y,
                           text=str(value),
                           font=("Arial", 8))

    canvas.create_line(left, top, left, bottom, width=2)
    canvas.create_line(left, bottom, right, bottom, width=2)

    canvas.create_text(left - 45, (top + bottom) / 2,
                       text=ylabel, angle=90,
                       font=("Arial", 9))


# Convert cluster size into X coordinate
def get_x(N, left, right):
    return left + (N / 16.0) * (right - left)


# LEFT GRAPH: S/I ratio
left1 = 65
right1 = 425

canvas.create_text(245, 45,
                   text="S/I improves with cluster size",
                   font=("Arial", 12))

draw_grid(left1, right1, 30, 5, "S/I (dB)")

points = []

for i in range(len(N_values)):

    x = get_x(N_values[i], left1, right1)
    y = bottom - (SI_values[i] / 30.0) * (bottom - top)

    points.append((x, y))

    canvas.create_oval(x-4, y-4, x+4, y+4,
                       fill="blue", outline="blue")

for i in range(len(points)-1):
    canvas.create_line(
        points[i][0], points[i][1],
        points[i+1][0], points[i+1][1],
        fill="blue", width=2
    )

# 18 dB requirement line
y18 = bottom - (18.0 / 30.0) * (bottom - top)

canvas.create_line(left1, y18, right1, y18,
                   fill="red", dash=(5, 3), width=2)

canvas.create_text(left1 + 65, y18 - 10,
                   text="18 dB requirement",
                   fill="red", font=("Arial", 8))

canvas.create_text(245, 345,
                   text="Cluster size N",
                   font=("Arial", 9))


# RIGHT GRAPH: Channels per cell
left2 = 535
right2 = 895

canvas.create_text(715, 45,
                   text="Channels per cell fall with N",
                   font=("Arial", 12))

draw_grid(left2, right2, 450, 50, "Channels per cell")

for i in range(len(N_values)):

    x = get_x(N_values[i], left2, right2)

    height = (channels_values[i] / 450.0) * (bottom - top)
    y = bottom - height

    canvas.create_rectangle(
        x-16, y, x+16, bottom,
        fill="green", outline="green"
    )

canvas.create_text(715, 345,
                   text="Cluster size N",
                   font=("Arial", 9))


# Result caption
canvas.create_text(
    475, 390,
    text="Figure 17.2: S/I and channels per cell versus cluster size",
    font=("Arial", 9, "italic")
)

canvas.create_text(
    475, 420,
    text="Result: N = 7 is the smallest cluster size meeting the 18 dB requirement.",
    font=("Arial", 9, "bold")
)

root.mainloop()
