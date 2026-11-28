import unittest
from types import SimpleNamespace

import customtkinter as ctk

from ctk_split_pane import CTkSplitPane


class TestCTkSplitPane(unittest.TestCase):
    def setUp(self):
        ctk.set_appearance_mode("dark")
        self.app = ctk.CTk()
        self.app.geometry("1000x600")
        self.split = CTkSplitPane(
            self.app,
            orientation="horizontal",
            initial=320,
            default=320,
            min_first=500,
            min_second=320,
            divider_width=10,
            grip="dots",
        )
        self.split.pack(fill="both", expand=True)
        self.app.update()

    def tearDown(self):
        _destruir_app(self.app)

    def test_tamanho_inicial(self):
        self.assertEqual(self.split.get_second_size(), 320)
        self.assertEqual(self.split.get_default_size(), 320)

    def test_minimo_do_segundo(self):
        self.split.set_second_size(100)
        self.assertEqual(self.split.get_second_size(), 320)

    def test_maximo_respeita_primeiro(self):
        self.split.set_second_size(800)
        self.assertEqual(self.split.get_second_size(), 490)

    def test_reset(self):
        self.split.set_second_size(400)
        self.assertEqual(self.split.get_second_size(), 400)
        self.split.reset()
        self.assertEqual(self.split.get_second_size(), 320)

    def test_ocultar_mostrar_preserva_tamanho(self):
        self.split.set_second_size(400)
        self.split.hide_second()
        self.app.update()
        self.assertFalse(self.split.is_second_visible)
        self.split.set_second_size(450)
        self.split.show_second()
        self.app.update()
        self.assertTrue(self.split.is_second_visible)
        self.assertEqual(self.split.get_second_size(), 450)
        self.split.reset()
        self.assertEqual(self.split.get_second_size(), 320)

    def test_tres_pontinhos(self):
        self.app.update()
        self.assertEqual(len(self.split._divider.find_all()), 3)

    def test_arraste_e_limite(self):
        # Arrastar para a esquerda aumenta o segundo painel.
        self.split._iniciar_arraste(SimpleNamespace(x_root=500))
        self.split._arrastar(SimpleNamespace(x_root=400))
        self.assertEqual(self.split.get_second_size(), 420)
        # Arrastar para a direita não reduz abaixo do mínimo (320).
        self.split._arrastar(SimpleNamespace(x_root=900))
        self.assertEqual(self.split.get_second_size(), 320)
        self.split._finalizar_arraste()

    def test_tema(self):
        ctk.set_appearance_mode("light")
        self.app.update()
        cor_clara = self.split._divider.cget("bg")
        ctk.set_appearance_mode("dark")
        self.app.update()
        cor_escura = self.split._divider.cget("bg")
        self.assertTrue(cor_clara)
        self.assertTrue(cor_escura)
        self.assertNotEqual(cor_clara, cor_escura)


class TestVertical(unittest.TestCase):
    def setUp(self):
        ctk.set_appearance_mode("dark")
        self.app = ctk.CTk()
        self.app.geometry("600x600")
        self.split = CTkSplitPane(
            self.app,
            orientation="vertical",
            initial=200,
            default=180,
            min_first=200,
            min_second=150,
            divider_width=10,
            grip="dots",
        )
        self.split.pack(fill="both", expand=True)
        self.app.update()

    def tearDown(self):
        _destruir_app(self.app)

    def test_tamanho_e_reset(self):
        self.assertEqual(self.split.get_second_size(), 200)
        self.split.reset()
        self.assertEqual(self.split.get_second_size(), 180)
        self.assertEqual(len(self.split._divider.find_all()), 3)

    def test_minimo(self):
        self.split.set_second_size(50)
        self.assertEqual(self.split.get_second_size(), 150)


def _destruir_app(app) -> None:
    """Cancela callbacks pendentes do Tk antes de destruir a janela."""
    try:
        for after_id in app.tk.call("after", "info"):
            try:
                app.after_cancel(after_id)
            except Exception:
                pass
    except Exception:
        pass
    app.destroy()


if __name__ == "__main__":
    unittest.main()
