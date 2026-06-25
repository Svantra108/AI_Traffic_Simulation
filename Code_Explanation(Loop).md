# Intelligent Agent: Traffic Light Simulation

## Overview
This program simulates a basic Intelligent Agent (an automated car) navigating a simple environment (a road). The environment features a dynamic element (a traffic light) that alternates states (`RED` and `GREEN`) at a fixed 5-second interval. The agent evaluates its environment at a specific trigger point (`CHECK POINT`) and alters its behavior accordingly.

## Core Components and Logic

### 1. The Environment (`_draw_scene`)
The environment is rendered using Python's standard GUI library, `tkinter`. 
* The visual elements (road, sky, grass, dashed lines, and the traffic pole) are drawn statically on a `Canvas`.
* The environment provides coordinates that act as hardcoded logic triggers, specifically `self.checkpoint_x = 560`.

### 2. The Traffic Light System (`_toggle_light`)
The traffic light operates completely independently from the car's movement loop.
* **Initialization:** At runtime, the light is randomly seeded as either `RED` or `GREEN` using `random.choice()`.
* **The Cycle:** An asynchronous loop is established using `self.root.after(self.LIGHT_INTERVAL, self._toggle_light)`. Every 5000ms (5 seconds), this function triggers, swapping the `self.light_state` variable and refreshing the UI colors.
* **The Release Trigger:** When the light flips to `GREEN`, it checks if the car is currently in a `STOPPED` state. If so, it overrides the car's state back to `MOVING`, acting as an external event trigger.

### 3. The Agent / Car (`_animate`)
The car is the reactive agent in this system. It operates on a continuous 16ms tick rate (~60 frames per second), updating its position incrementally (`self.car_speed = 2`).

**The Decision Engine:**
As the car moves, the script constantly evaluates the position of the car's front bumper (`car_front`).
* **Condition 1:** If the car has NOT passed the checkpoint, and its front bumper crosses the `checkpoint_x` threshold, the agent evaluates `self.light_state`.
* **Action (RED):** If the light is `RED`, the agent's state becomes `STOPPED`. The function returns early, skipping the movement logic for that frame.
* **Action (GREEN):** If the light is `GREEN`, the agent flags `self.passed_checkpoint = True` and continues moving.

### 4. The Infinite Loop Upgrade (The Fix)
In the updated version of the code, the simulation runs infinitely rather than halting when the car exits the screen. 

**How the loop works:**
```python
if self.car_x > self.W + 30:
    self._move_car_by(20 - self.car_x)   # Teleport back to x=20
    self.passed_checkpoint = False
    self._update_status()
    self.root.after(16, self._animate)   # Keep the loop alive
    return