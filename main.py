import math
import random
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.uix.label import Label
from kivy.uix.widget import Widget

Window.clearcolor = (0.015, 0.008, 0.015, 1)

RAMP = " .:-=+*#%@"
SCRAMBLE = "!@#$%^&*<>?/\\|~01"
COLS, ROWS = 46, 56


def bump(t, t0, w):
  return math.exp(-(((t - t0) / w) ** 2))


def slit_factor(t):
  cycle = t % 13.5
  if 7.5 < cycle < 10.5:
    return math.sin(((cycle - 7.5) / 3.0) * math.pi)
  return 0.0


def glitch_amount(t):
  cycle = t % 13.5
  g = 0.0
  for tg, w, amp in [
      (3.2, 0.08, 0.7),
      (6.8, 0.12, 1.0),
      (7.5, 0.15, 0.9),
      (11.8, 0.18, 1.0),
  ]:
    g = max(g, amp * bump(cycle, tg, w))
  return g


class CrimsonEyeWidget(Widget):

  def __init__(self, **kwargs):
    super().__init__(**kwargs)
    self.t = 0.0
    self.gx = 0.0
    self.gy = 0.0
    self.target_gx = 0.0
    self.target_gy = 0.0
    self.click_pulse = 0.0

    # توليد ألياف القزحية وعروق العين مسبقاً
    rng = random.Random(42)
    self.fibers = [[0.0] * COLS for _ in range(ROWS)]
    self.veins = [[0.0] * COLS for _ in range(ROWS)]
    self.pores = [
        [rng.random() * 0.25 for _ in range(COLS)] for _ in range(ROWS)
    ]

    cx, cy = COLS / 2.0, ROWS / 2.0
    for r in range(ROWS):
      for c in range(COLS):
        dx = (c - cx) / (COLS * 0.45)
        dy = (r - cy) / (ROWS * 0.36)
        ang = math.atan2(dy, dx)
        rad = math.hypot(dx, dy)
        self.fibers[r][c] = (
            0.55
            + 0.25 * math.sin(ang * 42.0 + rng.uniform(-0.3, 0.3))
            + 0.20 * math.cos(ang * 84.0 - rad * 18.0)
        )

    for _ in range(26):
      a0 = rng.uniform(0, 2 * math.pi)
      for step in range(32):
        rr = 0.46 + step * 0.016
        aa = a0 + 0.18 * math.sin(step * 0.25 + a0 * 3.0)
        vx = int(cx + rr * math.cos(aa) * (COLS * 0.45))
        vy = int(cy + rr * math.sin(aa) * (ROWS * 0.36))
        if 0 <= vx < COLS and 0 <= vy < ROWS:
          self.veins[vy][vx] = min(1.0, self.veins[vy][vx] + 0.7)

    self.label = Label(
        text="",
        markup=True,
        font_name="RobotoMono-Regular",
        halign="center",
        valign="middle",
    )
    self.add_widget(self.label)
    self.bind(size=self._update_layout, pos=self._update_layout)
    Clock.schedule_interval(self.update, 1.0 / 24.0)

  def _update_layout(self, *args):
    self.label.size = self.size
    self.label.pos = self.pos
    font_w = self.width / (COLS * 0.62)
    font_h = self.height / (ROWS * 1.15)
    self.label.font_size = max(10, min(font_w, font_h))

  def on_touch_down(self, touch):
    self._set_gaze_from_touch(touch)
    self.click_pulse = 1.0
    return True

  def on_touch_move(self, touch):
    self._set_gaze_from_touch(touch)
    return True

  def _set_gaze_from_touch(self, touch):
    if self.width > 0 and self.height > 0:
      nx = (touch.x - self.center_x) / (self.width * 0.4)
      ny = (touch.y - self.center_y) / (self.height * 0.4)
      self.target_gx = max(-0.65, min(0.65, nx))
      self.target_gy = max(-0.55, min(0.55, -ny))

  def update(self, dt):
    self.t += dt
    t = self.t
    self.click_pulse = max(0.0, self.click_pulse - dt * 2.4)

    # حركة سلسة للبؤبؤ نحو اللمس + حركة تلقائية خفيفة
    auto_x = self.target_gx + math.sin(t * 1.1) * 0.08
    auto_y = self.target_gy + math.cos(t * 0.9) * 0.06
    self.gx += (auto_x - self.gx) * 0.25
    self.gy += (auto_y - self.gy) * 0.25

    cycle = t % 13.5
    blink = (
        bump(cycle, 2.2, 0.08)
        + bump(cycle, 5.4, 0.08)
        + 0.7 * self.click_pulse
    )
    slit = slit_factor(t)
    g = glitch_amount(t)
    lid_open = max(0.03, min(0.72, 0.56 - 0.52 * blink + 0.14 * slit))

    pulse = 0.03 * math.sin(t * 4.5) - 0.06 * self.click_pulse
    pup_r = 0.17 + pulse
    iris_r = 0.44

    cx, cy = COLS / 2.0, ROWS / 2.0
    lines = []

    for r in range(ROWS):
      ny = (r - cy) / (ROWS * 0.36)
      shift = (
          int(random.uniform(-5, 5) * g)
          if (g > 0.1 and random.random() < g * 0.45)
          else 0
      )
      row_chars = []

      for c in range(COLS):
        sc = (c - shift) % COLS
        nx = (sc - cx) / (COLS * 0.45)
        rad = math.hypot(nx, ny)
        arch = lid_open * (max(0.0, 1.0 - nx * nx) ** 0.85)
        in_opening = abs(ny) < arch
        in_eyeball = rad < 1.0

        ix = nx - self.gx * 0.55
        iy = ny - self.gy * 0.55
        ir = math.hypot(ix, iy)

        if slit > 0.01:
          slit_w = max(0.02, pup_r * (1.0 - 0.78 * slit))
          slit_h = pup_r * (1.0 + 0.85 * slit)
          is_pupil = math.hypot(ix / slit_w, iy / slit_h) < 1.0
        else:
          is_pupil = ir < pup_r

        is_iris = (ir < iris_r) and (not is_pupil)

        # حساب الإضاءة واللون
        val = 0.0
        cr, cg, cb = 0.6, 0.1, 0.1

        if not in_opening:
          val = 0.14 + self.pores[r][sc] + 0.07 * math.sin(r * 0.45 + t * 3.0)
          # قطرات حمراء أثناء تحول البؤبؤ
          if slit > 0.2:
            for drip_x, spd in [(-0.22, 1.4), (0.05, 1.9), (0.28, 1.2)]:
              drip_y = ((t * spd) % 0.75) + 0.2
              if abs(nx - drip_x) < 0.04 and 0.18 < ny < drip_y:
                val = 0.9
                cr, cg, cb = 1.0, 0.05, 0.05
        elif in_eyeball:
          if math.hypot(ix + 0.11, iy + 0.11) < 0.055:
            val = 1.0
            cr, cg, cb = 1.0, 0.95, 0.95
          elif is_pupil:
            val = 0.05
            cr, cg, cb = 0.25, 0.0, 0.0
          elif is_iris:
            limbus = max(0.25, min(1.0, 1.0 - ((ir - (iris_r - 0.06)) / 0.06)))
            val = max(0.2, min(1.0, self.fibers[r][sc] * limbus * 1.15))
            cr, cg, cb = 1.0, 0.06, 0.06
          else:
            edge_shade = max(
                0.15, min(1.0, 1.0 - (abs(ny) / (arch + 1e-4)) ** 2.2)
            )
            vn = self.veins[r][sc]
            val = 0.78 * edge_shade + 0.15 * vn
            cr = 0.95
            cg = max(0.1, 0.88 - vn * 0.75)
            cb = cg

        if val < 0.04:
          row_chars.append(" ")
          continue

        idx = min(len(RAMP) - 1, int(val * (len(RAMP) - 1)))
        ch = RAMP[idx]
        if g > 0.25 and random.random() < g * 0.25:
          ch = random.choice(SCRAMBLE)
        if ch in ("[", "]"):
          ch = "#"

        r_hex = int(max(0, min(255, val * cr * 255)))
        g_hex = int(max(0, min(255, val * cg * 255)))
        b_hex = int(max(0, min(255, val * cb * 255)))
        row_chars.append(f"[color=#{r_hex:02x}{g_hex:02x}{b_hex:02x}]{ch}[/color]")

      lines.append("".join(row_chars))

    self.label.text = "\n".join(lines)


class CrimsonEyeApp(App):

  def build(self):
    self.title = "Crimson Eye"
    return CrimsonEyeWidget()


if __name__ == "__main__":
  CrimsonEyeApp().run()
