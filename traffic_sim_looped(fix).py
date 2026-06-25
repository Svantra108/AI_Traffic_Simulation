import tkinter as tk
import random


class TrafficSimulation:
    CAR_W = 95
    CAR_H = 42
    LIGHT_INTERVAL = 5000  # 5 seconds in ms

    def __init__(self, root):
        self.root = root
        self.root.title("Intelligent Agent — Traffic Light Simulation")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")

        # Canvas
        self.W, self.H = 880, 330
        self.canvas = tk.Canvas(
            self.root, width=self.W, height=self.H,
            bg="#87CEEB", highlightthickness=0
        )
        self.canvas.pack(padx=12, pady=12)

        # Status bar at bottom
        self.status_var = tk.StringVar()
        tk.Label(
            self.root, textvariable=self.status_var,
            font=("Consolas", 12, "bold"),
            bg="#1a1a2e", fg="#00ff88", pady=7
        ).pack(fill=tk.X, padx=12, pady=(0, 12))

        # Road geometry
        self.road_top = 205
        self.road_bot = 285
        self.road_mid = (self.road_top + self.road_bot) // 2

        # Key x positions
        self.checkpoint_x = 560
        self.pole_x = self.checkpoint_x + 65

        # Car state
        self.car_x = 20
        self.car_speed = 2
        self.state = "MOVING"          # MOVING | STOPPED | DONE
        self.passed_checkpoint = False

        # Traffic light — random starting colour each run
        self.light_state = random.choice(["RED", "GREEN"])

        # Build everything
        self._draw_scene()
        self._init_traffic_light()
        self._init_car()

        # Start loops
        self.root.after(self.LIGHT_INTERVAL, self._toggle_light)
        self._animate()

    # ------------------------------------------------------------------ scene
    def _draw_scene(self):
        c = self.canvas

        # Sky
        c.create_rectangle(0, 0, self.W, self.road_top, fill="#87CEEB", outline="")

        # Grass strip below road
        c.create_rectangle(0, self.road_bot, self.W, self.H, fill="#5a8a3c", outline="")

        # Road surface
        c.create_rectangle(0, self.road_top, self.W, self.road_bot, fill="#484848", outline="")

        # Road edge lines
        c.create_line(0, self.road_top, self.W, self.road_top, fill="#ffffff", width=2)
        c.create_line(0, self.road_bot, self.W, self.road_bot, fill="#ffffff", width=2)

        # Dashed yellow centre line
        for x in range(0, self.W, 70):
            c.create_rectangle(x, self.road_mid - 3, x + 40, self.road_mid + 3,
                               fill="#ffdd00", outline="")

        # ROAD label
        c.create_text(70, self.road_mid, text="ROAD", fill="#cccccc",
                      font=("Arial", 10, "bold"))

        # Checkpoint dashed line
        c.create_line(self.checkpoint_x, self.road_top - 35, self.checkpoint_x, self.road_bot,
                      fill="#FFD700", width=2, dash=(8, 5))
        c.create_text(self.checkpoint_x, self.road_top - 46,
                      text="CHECK POINT", fill="#333333", font=("Arial", 9, "bold"))

        # Traffic light pole
        c.create_rectangle(self.pole_x - 5, 75, self.pole_x + 5, self.road_top,
                           fill="#555555", outline="")

        # Light housing box
        lx1 = self.pole_x - 24
        ly1 = 63
        lx2 = self.pole_x + 24
        ly2 = 155
        c.create_rectangle(lx1, ly1, lx2, ly2, fill="#222222", outline="#111111", width=2)
        self._lx1, self._ly1 = lx1, ly1
        c.create_text(self.pole_x, ly2 + 13,
                      text="Traffic Light", fill="#444444", font=("Arial", 8))

    # ---------------------------------------------------------- traffic light
    def _init_traffic_light(self):
        c = self.canvas
        cx = self.pole_x
        r = 15
        ry_red   = self._ly1 + 26
        ry_green = self._ly1 + 66

        red_fill   = "#FF2222" if self.light_state == "RED"   else "#330000"
        green_fill = "#22FF22" if self.light_state == "GREEN" else "#003300"

        self.oval_red   = c.create_oval(cx - r, ry_red   - r, cx + r, ry_red   + r,
                                        fill=red_fill,   outline="#111")
        self.oval_green = c.create_oval(cx - r, ry_green - r, cx + r, ry_green + r,
                                        fill=green_fill, outline="#111")
        self.light_label = c.create_text(
            cx, self._ly1 - 16, text=self.light_state,
            fill="red" if self.light_state == "RED" else "#00cc00",
            font=("Arial", 10, "bold")
        )
        self._update_status()

    def _refresh_light_visuals(self):
        is_red = self.light_state == "RED"
        self.canvas.itemconfig(self.oval_red,   fill="#FF2222" if is_red else "#330000")
        self.canvas.itemconfig(self.oval_green, fill="#003300" if is_red else "#22FF22")
        self.canvas.itemconfig(
            self.light_label,
            text=self.light_state,
            fill="red" if is_red else "#00cc00"
        )

    def _toggle_light(self):
        self.light_state = "GREEN" if self.light_state == "RED" else "RED"
        self._refresh_light_visuals()

        # If car was waiting at checkpoint, let it go
        if self.state == "STOPPED" and self.light_state == "GREEN":
            self.state = "MOVING"
            self.passed_checkpoint = True

        self._update_status()
        self.root.after(self.LIGHT_INTERVAL, self._toggle_light)

    # ------------------------------------------------------------------- car
    def _init_car(self):
        c = self.canvas
        x = self.car_x
        y = self.road_top + 9
        h = self.CAR_H
        w = self.CAR_W
        wr = 12

        self.c_body = c.create_rectangle(x, y + 15, x + w, y + h,
                                         fill="#1e90ff", outline="#0a0050", width=2)
        self.c_roof = c.create_rectangle(x + 15, y, x + w - 15, y + 15,
                                         fill="#4169e1", outline="#0a0050", width=1)
        self.c_wind = c.create_rectangle(x + 17, y + 2, x + w - 17, y + 13,
                                         fill="#aaddff", outline="#0a0050", width=1)
        self.c_w1   = c.create_oval(x + 15 - wr, y + h - wr,
                                    x + 15 + wr, y + h + wr,
                                    fill="#111111", outline="#555555")
        self.c_w2   = c.create_oval(x + w - 15 - wr, y + h - wr,
                                    x + w - 15 + wr, y + h + wr,
                                    fill="#111111", outline="#555555")
        self.c_head = c.create_rectangle(x + w - 6, y + 19, x + w, y + 30,
                                         fill="#ffffaa", outline="#999999")

    def _move_car_by(self, dx):
        for item in (self.c_body, self.c_roof, self.c_wind,
                     self.c_w1, self.c_w2, self.c_head):
            self.canvas.move(item, dx, 0)
        self.car_x += dx

    # -------------------------------------------------------------- main loop
    def _animate(self):
        if self.state == "MOVING":
            car_front = self.car_x + self.CAR_W

            # Car has exited the screen — reset back to the start
            if self.car_x > self.W + 30:
                self._move_car_by(20 - self.car_x)   # teleport back to x=20
                self.passed_checkpoint = False
                self._update_status()
                self.root.after(16, self._animate)    # keep the loop alive!
                return

            # Hit the checkpoint (only evaluated once)
            if not self.passed_checkpoint and car_front >= self.checkpoint_x:
                if self.light_state == "RED":
                    self.state = "STOPPED"
                    self._update_status()
                    self.root.after(16, self._animate)
                    return
                else:
                    self.passed_checkpoint = True
                    self._update_status()

            self._move_car_by(self.car_speed)

            # Update approaching status each frame
            if not self.passed_checkpoint:
                self.status_var.set(
                    f"Car approaching checkpoint...  [ Light is: {self.light_state} ]"
                )

        # STOPPED: car sits still; _toggle_light will resume it when GREEN
        self.root.after(16, self._animate)

    def _update_status(self):
        if self.state == "MOVING" and self.passed_checkpoint:
            self.status_var.set("🟢  GREEN — Car passed through the checkpoint!")
        elif self.state == "MOVING":
            self.status_var.set(
                f"Car approaching checkpoint...  [ Light is: {self.light_state} ]"
            )
        elif self.state == "STOPPED":
            self.status_var.set(
                "🔴  RED — Car STOPPED at checkpoint. Waiting for GREEN..."
            )
        elif self.state == "DONE":
            self.status_var.set("✅  Car has exited the road. Simulation complete.")


if __name__ == "__main__":
    root = tk.Tk()
    TrafficSimulation(root)
    root.mainloop()
