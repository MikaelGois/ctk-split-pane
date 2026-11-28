"""A resizable split-pane widget for CustomTkinter.

The widget manages two panes and a draggable divider with three grip dots,
double-click reset, minimum sizes and dark/light appearance support.
"""

from __future__ import annotations

import tkinter as tk
from typing import Callable, Literal, Union

import customtkinter as ctk

Color = Union[str, tuple[str, str]]
Orientation = Literal["horizontal", "vertical"]
Grip = Literal["dots", "line", "none"]


class CTkSplitPane(ctk.CTkFrame):
    """Two resizable panes separated by a draggable divider.

    The content of each pane must be created inside ``split.first`` or
    ``split.second``::

        split = CTkSplitPane(parent, initial=280, min_second=280)
        split.pack(fill="both", expand=True)

        left = ctk.CTkFrame(split.first)
        left.pack(fill="both", expand=True)
        right = ctk.CTkFrame(split.second)
        right.pack(fill="both", expand=True)

    Args:
        master: Parent widget.
        orientation: ``"horizontal"`` (panes side by side) or ``"vertical"``.
        initial: Initial size of the second pane. Defaults to ``default``.
        default: Size restored by double-click/reset.
        min_first: Minimum size of the first pane.
        min_second: Minimum size of the second pane. The divider never goes
            below this value.
        divider_width: Thickness of the divider in pixels.
        grip: ``"dots"``, ``"line"`` or ``"none"``.
        divider_color: Divider color or ``(light, dark)`` tuple.
        grip_color: Grip color or ``(light, dark)`` tuple.
        hover_color: Divider color while the mouse is over it.
        cursor: Divider cursor; defaults to the appropriate resize cursor.
        on_resize: Called with the new second-pane size after a resize.
        on_reset: Called after a reset.
        first_pane_kwargs: Extra options for the first internal CTkFrame.
        second_pane_kwargs: Extra options for the second internal CTkFrame.
        **kwargs: Passed to ``customtkinter.CTkFrame``.
    """

    def __init__(
        self,
        master,
        *,
        orientation: Orientation = "horizontal",
        initial: int | None = None,
        default: int | None = None,
        min_first: int = 120,
        min_second: int = 120,
        divider_width: int = 10,
        grip: Grip = "dots",
        divider_color: Color = ("#d9d9d9", "#3a3a3a"),
        grip_color: Color = ("#8a8a8a", "#9a9a9a"),
        hover_color: Color = ("#c8c8c8", "#4a4a4a"),
        cursor: str | None = None,
        on_resize: Callable[[int], None] | None = None,
        on_reset: Callable[[], None] | None = None,
        first_pane_kwargs: dict | None = None,
        second_pane_kwargs: dict | None = None,
        **kwargs,
    ) -> None:
        self._orientation: Orientation = (
            "vertical" if orientation == "vertical" else "horizontal"
        )
        self._divider_width = max(4, int(divider_width))
        self._min_first = max(0, int(min_first))
        self._min_second = max(0, int(min_second))
        self._grip: Grip = grip if grip in ("dots", "line", "none") else "dots"

        default_size = int(default if default is not None else (initial if initial is not None else 250))
        self._default = max(self._min_second, default_size)
        initial_size = int(initial) if initial is not None else self._default
        self._size_second = max(self._min_second, initial_size)

        self._divider_color = divider_color
        self._grip_color = grip_color
        self._hover_color = hover_color
        self._cursor = cursor or (
            "sb_h_double_arrow"
            if self._orientation == "horizontal"
            else "sb_v_double_arrow"
        )

        self._on_resize = on_resize
        self._on_reset = on_reset
        self._second_visible = True
        self._hover = False
        self._drag_start: int | None = None
        self._drag_size: int | None = None
        self._atualizando = False

        super().__init__(master, **kwargs)

        first_kwargs = {"corner_radius": 0, "fg_color": "transparent"}
        if first_pane_kwargs:
            first_kwargs.update(first_pane_kwargs)
        second_kwargs = {"corner_radius": 0, "fg_color": "transparent"}
        if second_pane_kwargs:
            second_kwargs.update(second_pane_kwargs)

        self.first = ctk.CTkFrame(self, **first_kwargs)
        self.second = ctk.CTkFrame(self, **second_kwargs)

        # The internal panes must not grow according to their content;
        # the pane size is controlled by the split grid.
        for pane in (self.first, self.second):
            pane.grid_propagate(False)
            pane.configure(width=1, height=1)

        self._divider = tk.Canvas(
            self,
            width=self._divider_width if self._is_horizontal else 1,
            height=1 if self._is_horizontal else self._divider_width,
            bg=self._apply_appearance_mode(self._divider_color),
            highlightthickness=0,
            bd=0,
            relief="flat",
            cursor=self._cursor,
            takefocus=True,
        )

        self._montar_grid()
        self._configurar_eventos()
        self._aplicar_tamanho()
        self._desenhar()

    # ------------------------------------------------------------------
    # Propriedades
    # ------------------------------------------------------------------
    @property
    def _is_horizontal(self) -> bool:
        return self._orientation == "horizontal"

    @property
    def pane_a(self):
        """Alias for the first internal pane."""
        return self.first

    @property
    def pane_b(self):
        """Alias for the second internal pane."""
        return self.second

    @property
    def is_second_visible(self) -> bool:
        return self._second_visible

    def get_second_size(self) -> int:
        return self._size_second

    def get_default_size(self) -> int:
        return self._default

    # ------------------------------------------------------------------
    # Grid
    # ------------------------------------------------------------------
    def _montar_grid(self) -> None:
        if self._is_horizontal:
            self.grid_rowconfigure(0, weight=1)
            self.grid_columnconfigure(0, weight=1)
            self.grid_columnconfigure(
                1, weight=0, minsize=self._divider_width
            )
            self.grid_columnconfigure(
                2, weight=0, minsize=self._size_second
            )
            self.first.grid(row=0, column=0, sticky="nsew")
            self._divider.grid(row=0, column=1, sticky="ns")
            self.second.grid(row=0, column=2, sticky="nsew")
        else:
            self.grid_rowconfigure(0, weight=1)
            self.grid_rowconfigure(
                1, weight=0, minsize=self._divider_width
            )
            self.grid_rowconfigure(
                2, weight=0, minsize=self._size_second
            )
            self.grid_columnconfigure(0, weight=1)
            self.first.grid(row=0, column=0, sticky="nsew")
            self._divider.grid(row=1, column=0, sticky="ew")
            self.second.grid(row=2, column=0, sticky="nsew")

    def _configurar_eventos(self) -> None:
        self.bind("<Configure>", self._ao_redimensionar, add="+")
        self._divider.bind("<Configure>", self._ao_configurar_divisor, add="+")
        self._divider.bind("<ButtonPress-1>", self._iniciar_arraste)
        self._divider.bind("<B1-Motion>", self._arrastar)
        self._divider.bind("<ButtonRelease-1>", self._finalizar_arraste)
        self._divider.bind("<Double-Button-1>", self._resetar_evento)
        self._divider.bind("<Enter>", self._entrar)
        self._divider.bind("<Leave>", self._sair)
        self._divider.bind("<Left>", lambda _e: self._tecla(1))
        self._divider.bind("<Right>", lambda _e: self._tecla(-1))
        self._divider.bind("<Up>", lambda _e: self._tecla(1))
        self._divider.bind("<Down>", lambda _e: self._tecla(-1))
        self._divider.bind("<Home>", lambda _e: self.reset())

    def _aplicar_tamanho(self) -> None:
        self._atualizando = True
        try:
            if not self._second_visible:
                if self._is_horizontal:
                    self.grid_columnconfigure(1, minsize=0)
                    self.grid_columnconfigure(2, minsize=0)
                else:
                    self.grid_rowconfigure(1, minsize=0)
                    self.grid_rowconfigure(2, minsize=0)
                return

            if self._is_horizontal:
                self.grid_columnconfigure(2, minsize=self._size_second)
            else:
                self.grid_rowconfigure(2, minsize=self._size_second)
        finally:
            self._atualizando = False

    def _max_second(self) -> int:
        total = self.winfo_width() if self._is_horizontal else self.winfo_height()
        if total <= 1:
            return max(self._min_second, self._default)
        return max(
            self._min_second,
            total - self._divider_width - self._min_first,
        )

    def _set_size(self, size: int, notificar: bool = True) -> None:
        novo = max(self._min_second, min(int(size), self._max_second()))
        alterou = novo != self._size_second
        self._size_second = novo
        self._aplicar_tamanho()
        if alterou and notificar and self._on_resize is not None:
            self._on_resize(novo)

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------
    def set_second_size(self, size: int) -> None:
        self._set_size(size)

    def reset(self) -> None:
        self._set_size(self._default)
        if self._on_reset is not None:
            self._on_reset()
        return "break"

    def set_default_size(self, size: int) -> None:
        self._default = max(self._min_second, int(size))

    def set_min_second(self, size: int) -> None:
        self._min_second = max(0, int(size))
        if self._default < self._min_second:
            self._default = self._min_second
        self._set_size(max(self._size_second, self._min_second))

    def set_min_first(self, size: int) -> None:
        self._min_first = max(0, int(size))
        self._set_size(self._size_second)

    def hide_second(self) -> None:
        if not self._second_visible:
            return
        self._second_visible = False
        self.second.grid_remove()
        self._divider.grid_remove()
        self._atualizando = True
        try:
            if self._is_horizontal:
                self.grid_columnconfigure(1, minsize=0)
                self.grid_columnconfigure(2, minsize=0)
            else:
                self.grid_rowconfigure(1, minsize=0)
                self.grid_rowconfigure(2, minsize=0)
        finally:
            self._atualizando = False

    def show_second(self) -> None:
        if self._second_visible:
            return
        self._second_visible = True
        self._atualizando = True
        try:
            if self._is_horizontal:
                self.grid_columnconfigure(1, minsize=self._divider_width)
                self.grid_columnconfigure(2, minsize=self._size_second)
                self._divider.grid(row=0, column=1, sticky="ns")
                self.second.grid(row=0, column=2, sticky="nsew")
            else:
                self.grid_rowconfigure(1, minsize=self._divider_width)
                self.grid_rowconfigure(2, minsize=self._size_second)
                self._divider.grid(row=1, column=0, sticky="ew")
                self.second.grid(row=2, column=0, sticky="nsew")
        finally:
            self._atualizando = False
        self._desenhar()

    def toggle_second(self) -> None:
        if self._second_visible:
            self.hide_second()
        else:
            self.show_second()

    # ------------------------------------------------------------------
    # Eventos
    # ------------------------------------------------------------------
    def _ao_redimensionar(self, event=None) -> None:
        if self._atualizando or not self._second_visible:
            return
        maximo = self._max_second()
        if self._size_second > maximo:
            self._size_second = maximo
            self._aplicar_tamanho()

    def _ao_configurar_divisor(self, event=None) -> None:
        self._desenhar()

    def _iniciar_arraste(self, event) -> str:
        self._divider.focus_set()
        self._drag_start = (
            event.x_root if self._is_horizontal else event.y_root
        )
        self._drag_size = self._size_second
        return "break"

    def _arrastar(self, event) -> str:
        if self._drag_start is None or self._drag_size is None:
            return "break"
        posicao = event.x_root if self._is_horizontal else event.y_root
        delta = posicao - self._drag_start
        self._set_size(self._drag_size - delta)
        return "break"

    def _finalizar_arraste(self, event=None) -> str:
        self._drag_start = None
        self._drag_size = None
        return "break"

    def _resetar_evento(self, event=None) -> str:
        self.reset()
        return "break"

    def _tecla(self, direcao: int) -> str:
        passo = 10 if self._is_horizontal else 10
        self._set_size(self._size_second + direcao * passo)
        return "break"

    def _entrar(self, event=None) -> None:
        self._hover = True
        self._atualizar_cor_divisor()

    def _sair(self, event=None) -> None:
        self._hover = False
        self._atualizar_cor_divisor()

    # ------------------------------------------------------------------
    # Aparência
    # ------------------------------------------------------------------
    def _set_appearance_mode(self, mode_string: str) -> None:
        super()._set_appearance_mode(mode_string)
        if hasattr(self, "_divider"):
            self._atualizar_cor_divisor()
            self._desenhar()

    def _atualizar_cor_divisor(self) -> None:
        if not hasattr(self, "_divider"):
            return
        cor = (
            self._hover_color
            if self._hover and self._hover_color is not None
            else self._divider_color
        )
        try:
            self._divider.configure(
                bg=self._apply_appearance_mode(cor)
            )
        except Exception:
            pass

    def _desenhar(self) -> None:
        if not hasattr(self, "_divider"):
            return
        self._divider.delete("all")
        if self._grip == "none":
            return

        largura = self._divider.winfo_width()
        altura = self._divider.winfo_height()
        if largura <= 1 or altura <= 1:
            return

        cor = self._apply_appearance_mode(self._grip_color)
        if self._is_horizontal:
            x = largura / 2
            y = altura / 2
            if self._grip == "line":
                self._divider.create_line(
                    x, y - 12, x, y + 12, fill=cor, width=2
                )
            else:
                for dy in (-8, 0, 8):
                    self._divider.create_oval(
                        x - 1.5,
                        y + dy - 1.5,
                        x + 1.5,
                        y + dy + 1.5,
                        fill=cor,
                        outline="",
                    )
        else:
            x = largura / 2
            y = altura / 2
            if self._grip == "line":
                self._divider.create_line(
                    x - 12, y, x + 12, y, fill=cor, width=2
                )
            else:
                for dx in (-8, 0, 8):
                    self._divider.create_oval(
                        x + dx - 1.5,
                        y - 1.5,
                        x + dx + 1.5,
                        y + 1.5,
                        fill=cor,
                        outline="",
                    )
