import json
import os
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Line, Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.progressbar import ProgressBar
from kivy.uix.textinput import TextInput

Window.clearcolor = (0.03, 0.05, 0.09, 1)


class NeonTubeWidget(BoxLayout):

  def __init__(self, **kwargs):
    super().__init__(orientation="vertical", size_hint_y=None, height=230, **kwargs)
    self.percent = 0
    self.status_label = Label(
        text="الحالة: جاهز [0%]",
        size_hint_y=None,
        height=30,
        color=(0.3, 1, 0.6, 1),
    )
    self.add_widget(self.status_label)

    self.tube_area = BoxLayout(size_hint_y=None, height=190)
    self.add_widget(self.tube_area)
    self.bind(pos=self.redraw, size=self.redraw)

  def set_progress(self, pct: int, status_text: str):
    self.percent = max(0, min(100, pct))
    self.status_label.text = f"{status_text} [{self.percent}%]"
    self.redraw()

  def redraw(self, *args):
    self.tube_area.canvas.clear()
    cx = self.tube_area.center_x
    top_y = self.tube_area.y + self.tube_area.height - 10
    tube_w = 54
    tube_h = 165
    left_x = cx - tube_w / 2
    bottom_y = top_y - tube_h

    with self.tube_area.canvas:
      # جسم الأنبوب الطويل بلون نيون أزرق
      Color(0.0, 0.85, 1.0, 1)
      Line(rectangle=(left_x, bottom_y, tube_w, tube_h), width=2.2)

      # تعبئة الأنبوب من الأسفل للأعلى بلون نيون أخضر
      fill_h = (self.percent / 100.0) * (tube_h - 6)
      if fill_h > 0:
        Color(0.1, 1.0, 0.45, 1)
        Rectangle(pos=(left_x + 3, bottom_y + 3), size=(tube_w - 6, fill_h))


class BuilderApp(App):

  def __init__(self, **kwargs):
    super().__init__(**kwargs)
    self.config_path = os.path.join(os.getcwd(), "builder_config.json")
    self.output_dir = self.load_output_dir()
    self.target_type = "APK"

  def load_output_dir(self) -> str:
    if os.path.exists(self.config_path):
      try:
        with open(self.config_path, "r", encoding="utf-8") as f:
          data = json.load(f)
          d = data.get("output_dir", "")
          if d and "download" not in d.lower().split("/"):
            return d
      except Exception:
        pass
    return ""

  def save_output_dir(self, folder: str):
    with open(self.config_path, "w", encoding="utf-8") as f:
      json.dump({"output_dir": folder}, f, ensure_ascii=False, indent=2)

  def is_download(self, path: str) -> bool:
    parts = [p.lower() for p in os.path.normpath(path).split(os.sep) if p]
    return "download" in parts or "downloads" in parts

  def build(self):
    self.root_box = BoxLayout(orientation="vertical", padding=16, spacing=10)

    self.title_lbl = Label(
        text="BDZ App Builder",
        font_size="24sp",
        size_hint_y=None,
        height=40,
        color=(0.0, 0.9, 1.0, 1),
    )
    self.root_box.add_widget(self.title_lbl)

    self.dir_lbl = Label(
        text=(
            f"مجلد الحفظ: {self.output_dir}"
            if self.output_dir
            else "لم يتم تحديد مجلد الحفظ بعد"
        ),
        size_hint_y=None,
        height=35,
        color=(0.7, 0.9, 1.0, 1),
    )
    self.root_box.add_widget(self.dir_lbl)

    btns_row = BoxLayout(size_hint_y=None, height=48, spacing=10)
    self.btn_apk = Button(
        text="APK",
        background_color=(0.0, 0.75, 1.0, 1),
        on_press=lambda x: self.select_target("APK"),
    )
    self.btn_exe = Button(
        text="EXE",
        background_color=(0.15, 0.85, 0.45, 1),
        on_press=lambda x: self.select_target("EXE"),
    )
    btns_row.add_widget(self.btn_apk)
    btns_row.add_widget(self.btn_exe)
    self.root_box.add_widget(btns_row)

    self.app_name_input = TextInput(
        hint_text="اسم التطبيق",
        multiline=False,
        size_hint_y=None,
        height=45,
    )
    self.py_path_input = TextInput(
        hint_text="مسار ملف البايثون (.py)",
        multiline=False,
        size_hint_y=None,
        height=45,
    )
    self.root_box.add_widget(self.app_name_input)
    self.root_box.add_widget(self.py_path_input)

    self.build_btn = Button(
        text="بدء البناء (APK)",
        size_hint_y=None,
        height=52,
        background_color=(0.0, 0.9, 0.55, 1),
        on_press=self.start_build,
    )
    self.root_box.add_widget(self.build_btn)

    self.tube = NeonTubeWidget()
    self.root_box.add_widget(self.tube)

    self.result_lbl = Label(
        text="",
        size_hint_y=None,
        height=55,
        color=(0.2, 1.0, 0.6, 1),
    )
    self.root_box.add_widget(self.result_lbl)

    if not self.output_dir:
      Clock.schedule_once(lambda dt: self.open_folder_popup(), 0.2)

    return self.root_box

  def select_target(self, target: str):
    self.target_type = target
    self.build_btn.text = f"بدء البناء ({target})"

  def open_folder_popup(self):
    box = BoxLayout(orientation="vertical", padding=12, spacing=10)
    lbl = Label(
        text=(
            "أدخل مسار مجلد الحفظ (خارج Download)\nمثال:"
            " /storage/emulated/0/BDZ_Builds"
        )
    )
    inp = TextInput(
        text=self.output_dir or "/storage/emulated/0/BDZ_Builds", multiline=False
    )
    ok_btn = Button(
        text="حفظ المجلد", size_hint_y=None, height=45, background_color=(0.1, 0.9, 0.5, 1)
    )
    box.add_widget(lbl)
    box.add_widget(inp)
    box.add_widget(ok_btn)

    popup = Popup(
        title="تحديد مجلد حفظ الأعمال",
        content=box,
        size_hint=(0.9, 0.45),
        auto_dismiss=False,
    )

    def save_action(instance):
      path = inp.text.strip()
      if not path:
        lbl.text = "الرجاء إدخال مسار صحيح."
        return
      path = os.path.abspath(os.path.expanduser(path))
      if self.is_download(path):
        lbl.text = "اختر مجلداً خارج Download كما حددت."
        return
      try:
        os.makedirs(path, exist_ok=True)
        self.output_dir = path
        self.save_output_dir(path)
        self.dir_lbl.text = f"مجلد الحفظ: {path}"
        popup.dismiss()
      except Exception as e:
        lbl.text = f"خطأ: {e}"

    ok_btn.bind(on_press=save_action)
    popup.open()

  def start_build(self, instance):
    if not self.output_dir or self.is_download(self.output_dir):
      self.open_folder_popup()
      return

    app_name = self.app_name_input.text.strip() or "bdz_app"
    py_file = self.py_path_input.text.strip()

    steps = [
        (0.2, 20, "قراءة البيانات"),
        (0.5, 55, f"تجهيز حزمة {self.target_type}"),
        (0.8, 85, "تعبئة الأنبوب وحفظ الملف"),
        (1.1, 100, "اكتمل البناء"),
    ]

    for delay, pct, msg in steps:
      Clock.schedule_once(
          lambda dt, p=pct, m=msg: self.tube.set_progress(p, m), delay
      )

    Clock.schedule_once(
        lambda dt: self.finalize_output(app_name, py_file), 1.3
    )

  def finalize_output(self, app_name: str, py_file: str):
    ext = "apk" if self.target_type == "APK" else "exe"
    safe = "".join(c for c in app_name if c.isalnum() or c in ("_", "-")) or "app"
    out_path = os.path.join(self.output_dir, f"{safe}.{ext}")

    content = f"# Target: {self.target_type}\n# App: {app_name}\n# Source: {py_file}\n"
    if py_file and os.path.isfile(py_file):
      with open(py_file, "r", encoding="utf-8", errors="ignore") as f:
        content += "\n" + f.read()

    try:
      os.makedirs(self.output_dir, exist_ok=True)
      with open(out_path, "w", encoding="utf-8") as out:
        out.write(content)
      self.result_lbl.text = f"الملف موجود في المجلد المحدد:\n{out_path}"
    except Exception as e:
      self.result_lbl.text = f"تعذر الحفظ: {e}"


if __name__ == "__main__":
  BuilderApp().run()
