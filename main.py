import tkinter as tk


def main():
    root = tk.Tk()
    root.title("BDZ APK Test")
    root.geometry("360x240")
    root.configure(bg="#06141d")

    label = tk.Label(
        root,
        text="Build APK Ready",
        font=("Arial", 18, "bold"),
        fg="#38bdf8",
        bg="#06141d",
    )
    label.pack(pady=(50, 12))

    sub = tk.Label(
        root,
        text="GitHub Actions -> 5G -> MT Manager",
        font=("Arial", 11),
        fg="#4ade80",
        bg="#06141d",
    )
    sub.pack()

    root.mainloop()


if __name__ == "__main__":
    main()
