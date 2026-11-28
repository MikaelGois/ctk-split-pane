"""CTkSplitPane fixed-sidebar demo."""

import customtkinter as ctk

from ctk_split_pane import CTkSplitPane


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("CTkSplitPane — fixed sidebar demo")
app.geometry("900x600")

toolbar = ctk.CTkFrame(app, fg_color="transparent")
toolbar.pack(fill="x", padx=10, pady=(10, 0))

split = CTkSplitPane(
    app,
    flex="second",
    initial=220,
    default=220,
    min_first=180,
    min_second=500,
    divider_width=10,
    grip="dots",
)
split.pack(fill="both", expand=True, padx=10, pady=10)

sidebar = ctk.CTkFrame(split.first, corner_radius=6)
sidebar.pack(fill="both", expand=True)
ctk.CTkLabel(
    sidebar,
    text="Sidebar\n(fixed)",
    font=ctk.CTkFont(size=16, weight="bold"),
).pack(pady=(20, 10))
for name in ("Overview", "Files", "Settings"):
    ctk.CTkButton(sidebar, text=name, width=160).pack(pady=4)

content = ctk.CTkFrame(split.second, corner_radius=6)
content.pack(fill="both", expand=True)
ctk.CTkLabel(
    content,
    text="Main content\n(flexible)",
    font=ctk.CTkFont(size=20, weight="bold"),
).pack(expand=True)

theme_var = ctk.IntVar(value=0)


def toggle_theme():
    ctk.set_appearance_mode("light" if theme_var.get() == 1 else "dark")


ctk.CTkButton(
    toolbar,
    text="Reset sidebar (220)",
    width=150,
    command=lambda: split.reset(),
).pack(side="left", padx=4)
ctk.CTkButton(
    toolbar,
    text="Hide / Show sidebar",
    width=150,
    command=lambda: split.toggle_first(),
).pack(side="left", padx=4)
ctk.CTkSwitch(
    toolbar,
    text="Light theme",
    variable=theme_var,
    command=toggle_theme,
).pack(side="left", padx=16)

ctk.CTkLabel(
    toolbar,
    text="Drag the divider; double-click resets the sidebar.",
).pack(side="right")

app.mainloop()
