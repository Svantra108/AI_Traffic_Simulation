# Traffic Light Simulation — Code Explanation

## Overview

This program is a visual simulation of an **Intelligent Agent** — specifically, an automated car that perceives its environment (the traffic light) and acts on it (stop or go). It is built using **Python** and **Tkinter**, which is Python's built-in GUI library.

---

## What the Program Simulates

- A car drives along a road from left to right.
- There is a **checkpoint** marked on the road.
- A **traffic light** (RED or GREEN) is positioned near the checkpoint.
- The traffic light **starts randomly** (either RED or GREEN) every time the program is launched.
- The light **toggles automatically every 5 seconds** throughout the simulation.
- When the car reaches the checkpoint:
  - If the light is **GREEN** → the car passes through without stopping.
  - If the light is **RED** → the car stops and waits at the checkpoint.
  - Once the light turns **GREEN**, the stopped car resumes and passes through.
- A **status bar** at the bottom of the window shows what is happening in real time.

---

## Code Structure

The entire program is written as a single class called `TrafficSimulation`, with one entry point at the bottom.

### Constants (defined at the top of the class)

```python
CAR_W = 95          # Width of the car in pixels
CAR_H = 42          # Height of the car in pixels
LIGHT_INTERVAL = 5000  # How often the light toggles, in milliseconds (5 seconds)
```

---

### `__init__` — Constructor

This runs once when the program starts. It:

- Creates the **Tkinter window** and canvas (the drawing area).
- Adds a **status label** at the bottom of the window.
- Defines all the geometry — where the road is, where the checkpoint is, where the traffic light pole is.
- Sets up the **car's initial state** (`car_x = 20`, `state = "MOVING"`).
- Picks a **random starting colour** for the traffic light using `random.choice(["RED", "GREEN"])`.
- Calls all the drawing methods to build the scene.
- Starts the two loops — the **light toggle loop** and the **animation loop**.

---

### `_draw_scene` — Drawing the Background

Draws all the static (non-moving) parts of the simulation:

- **Sky** — a blue rectangle filling the top portion of the canvas.
- **Grass** — a green strip below the road.
- **Road** — a dark grey rectangle across the middle.
- **Road edge lines** — white lines along the top and bottom of the road.
- **Dashed yellow centre line** — drawn as a series of small yellow rectangles spaced apart.
- **Checkpoint line** — a dashed golden vertical line with a "CHECK POINT" label above it.
- **Traffic light pole** — a thin vertical rectangle.
- **Traffic light housing box** — the dark rectangular box that holds the red and green circles.

None of these elements move or change after being drawn.

---

### `_init_traffic_light` — Drawing the Traffic Light Circles

Draws the two light circles (red on top, green on bottom) inside the housing box.

- If the starting light is **RED**: the red circle is bright (`#FF2222`), green circle is dark (`#003300`).
- If the starting light is **GREEN**: the green circle is bright (`#22FF22`), red circle is dark (`#330000`).
- Also draws a text label above the box showing the current state ("RED" or "GREEN").
- Calls `_update_status()` to set the initial status bar text.

---

### `_refresh_light_visuals` — Updating the Light Colours

Called every time the light toggles. It uses `canvas.itemconfig()` to change the fill colour of the two ovals and the text label — without redrawing them from scratch.

---

### `_toggle_light` — The Light Timer Loop

This is a **recurring scheduled function** — it calls itself every 5 seconds using `root.after(LIGHT_INTERVAL, self._toggle_light)`.

Each time it runs it:

1. Flips `light_state` from `"RED"` to `"GREEN"` or vice versa.
2. Updates the visual circles and label via `_refresh_light_visuals()`.
3. Checks whether the car is currently stopped (`state == "STOPPED"`). If so, and the light just turned GREEN, it sets `state = "MOVING"` and marks `passed_checkpoint = True` so the car starts moving again.
4. Updates the status bar.
5. Schedules itself to run again after another 5 seconds.

---

### `_init_car` — Drawing the Car

Draws the car as a collection of six canvas shapes:

| Shape | Part |
|---|---|
| `c_body` | Main body rectangle (blue) |
| `c_roof` | Roof rectangle (slightly lighter blue) |
| `c_wind` | Windshield rectangle (light blue) |
| `c_w1` | Front wheel (dark oval) |
| `c_w2` | Rear wheel (dark oval) |
| `c_head` | Headlight (yellow rectangle) |

All six shapes are stored as instance variables so they can be moved together.

---

### `_move_car_by(dx)` — Moving the Car

Calls `canvas.move(item, dx, 0)` on all six car parts, shifting them `dx` pixels to the right. Also updates `self.car_x` to track the car's current left edge position.

---

### `_animate` — The Animation Loop

This is the **main game loop**, running every 16 milliseconds (~60 frames per second) via `root.after(16, self._animate)`.

Each frame it checks the car's state:

**If `state == "MOVING"`:**

- Checks if the car has scrolled off the right edge of the screen → sets `state = "DONE"` and stops the loop.
- Checks if the car's front edge (`car_x + CAR_W`) has reached `checkpoint_x`, and if `passed_checkpoint` is still `False`:
  - **RED light** → sets `state = "STOPPED"`, updates status, and returns early (car does not move).
  - **GREEN light** → sets `passed_checkpoint = True` and lets the car keep moving.
- If none of the above conditions triggered, calls `_move_car_by(car_speed)` to advance the car.
- Updates the status text to show the current light state while the car is approaching.

**If `state == "STOPPED"`:**

- The car does nothing. It just waits. The `_toggle_light` function is responsible for resuming it.

**If `state == "DONE"`:**

- The loop exits completely. The simulation is over.

---

### `_update_status` — Status Bar Text

Sets the status label text based on the current state:

| State | Message |
|---|---|
| Moving, not yet at checkpoint | `Car approaching checkpoint... [ Light is: RED/GREEN ]` |
| Moving, has passed checkpoint | `GREEN — Car passed through the checkpoint!` |
| Stopped | `RED — Car STOPPED at checkpoint. Waiting for GREEN...` |
| Done | `Car has exited the road. Simulation complete.` |

---

### Entry Point

```python
if __name__ == "__main__":
    root = tk.Tk()
    TrafficSimulation(root)
    root.mainloop()
```

Creates the Tkinter root window, instantiates the simulation class, and starts the Tkinter event loop (`mainloop()`), which keeps the window open and responsive.

---

## How the Intelligent Agent Concept Applies

| Agent Component | In This Program |
|---|---|
| **Sensors** | The car checks the traffic light state at the checkpoint |
| **Percept** | The current value of `light_state` ("RED" or "GREEN") |
| **Action** | Stop (`state = "STOPPED"`) or continue (`passed_checkpoint = True`) |
| **Environment** | The road, the checkpoint, and the traffic light |
| **Actuator** | The animation loop moving the car across the canvas |

The car does not have a fixed plan — it **reacts to what it perceives** at the moment it reaches the checkpoint, which is the core idea behind a simple reflex agent in AI.
