"""Demonstração do CTkSplitPane."""

import customtkinter as ctk

from ctk_split_pane import CTkSplitPane


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("CTkSplitPane — demo")
app.geometry("900x600")

barra = ctk.CTkFrame(app, fg_color="transparent")
barra.pack(fill="x", padx=10, pady=(10, 0))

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

esquerda = ctk.CTkFrame(split.first, corner_radius=6)
esquerda.pack(fill="both", expand=True)
ctk.CTkLabel(
    esquerda,
    text="Primeiro painel\n(editor)",
    font=ctk.CTkFont(size=18, weight="bold"),
).pack(expand=True)

direita = ctk.CTkFrame(split.second, corner_radius=6)
direita.pack(fill="both", expand=True)
ctk.CTkLabel(
    direita,
    text="Segundo painel\n(estruturas)",
    font=ctk.CTkFont(size=16, weight="bold"),
).pack(expand=True)

var_tema = ctk.IntVar(value=0)


def alternar_tema():
    ctk.set_appearance_mode("light" if var_tema.get() == 1 else "dark")


ctk.CTkButton(
    barra,
    text="Resetar (320)",
    width=120,
    command=lambda: split.reset(),
).pack(side="left", padx=4)
ctk.CTkButton(
    barra,
    text="Ocultar/Mostrar",
    width=130,
    command=lambda: split.toggle_second(),
).pack(side="left", padx=4)
ctk.CTkSwitch(
    barra,
    text="Tema claro",
    variable=var_tema,
    command=alternar_tema,
).pack(side="left", padx=16)

ctk.CTkLabel(
    barra,
    text="Arraste a divisória; duplo clique restaura o tamanho.",
).pack(side="right")

app.mainloop()
