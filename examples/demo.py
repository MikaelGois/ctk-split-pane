"""CTkSplitPane demo."""

import customtkinter as ctk

from ctk_split_pane import CTkSplitPane


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("CTkSplitPane — demo")
app.geometry("900x600")

toolbar = ctk.CTkFrame(app, fg_color="transparent")
toolbar.pack(fill="x", padx=10, pady=(10, 0))

split = CTkSplitPane(
    app,
    orientation="horizontal",
    initial=280,
    default=280,
    min_first=400,
    min_second=220,
    divider_width=10,
    grip="dots",
)
split.pack(fill="both", expand=True, padx=10, pady=10)

left = ctk.CTkFrame(split.first, corner_radius=6)
left.pack(fill="both", expand=True)
ctk.CTkLabel(
    left,
    text="First pane\n(content)",
    font=ctk.CTkFont(size=18, weight="bold"),
).pack(expand=True)

right = ctk.CTkFrame(split.second, corner_radius=6)
right.pack(fill="both", expand=True)
ctk.CTkLabel(
    right,
    text="Second pane\n(side panel)",
    font=ctk.CTkFont(size=16, weight="bold"),
).pack(expand=True)

theme_var = ctk.IntVar(value=0)


def toggle_theme():
    ctk.set_appearance_mode("light" if theme_var.get() == 1 else "dark")


ctk.CTkButton(
    toolbar,
    text="Reset (320)",
    width=120,
    command=lambda: split.reset(),
).pack(side="left", padx=4)
ctk.CTkButton(
    toolbar,
    text="Hide / Show",
    width=130,
    command=lambda: split.toggle_second(),
).pack(side="left", padx=4)
ctk.CTkSwitch(
    toolbar,
    text="Light theme",
    variable=theme_var,
    command=toggle_theme,
).pack(side="left", padx=16)

ctk.CTkLabel(
    toolbar,
    text="Drag the divider; double-click resets the size.",
).pack(side="right")

app.mainloop()
