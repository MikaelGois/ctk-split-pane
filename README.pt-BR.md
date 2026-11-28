# ctk-split-pane

Um widget de dois painéis redimensionáveis para
[CustomTkinter](https://github.com/TomSchimansky/CustomTkinter).

Oferece uma divisória arrastável com três pontinhos, duplo clique para
restaurar o tamanho padrão, tamanhos mínimos e suporte aos temas claro/escuro.

**Português** | [English](https://github.com/MikaelGois/ctk-split-pane/blob/main/README.md)

![Demonstração do CTkSplitPane](https://raw.githubusercontent.com/MikaelGois/ctk-split-pane/main/docs/demo.png)

```text
┌──────────────────────┬───────────────┐
│                      │               │
│   Primeiro painel    ║  Segundo      │
│                      │  painel       │
└──────────────────────┴───────────────┘
                       ↑
              arraste para redimensionar
```

## Instalação

```bash
pip install ctk-split-pane
```

## Uso

```python
import customtkinter as ctk
from ctk_split_pane import CTkSplitPane

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("900x600")

split = CTkSplitPane(
    app,
    orientation="horizontal",   # ou "vertical"
    initial=280,                # tamanho inicial do segundo painel
    default=280,                # tamanho restaurado no duplo clique
    min_first=400,              # mínimo do primeiro painel
    min_second=220,             # mínimo do segundo painel
)
split.pack(fill="both", expand=True, padx=10, pady=10)

esquerda = ctk.CTkFrame(split.first)
esquerda.pack(fill="both", expand=True)

direita = ctk.CTkFrame(split.second)
direita.pack(fill="both", expand=True)

app.mainloop()
```

O conteúdo de cada painel deve ser criado dentro de `split.first` /
`split.second` (ou dos aliases `split.pane_a` / `split.pane_b`).

## Recursos

- Orientação horizontal e vertical.
- Divisória arrastável.
- Três pontinhos verticais (ou horizontais) como indicador visual.
- Cursor de redimensionamento.
- Duplo clique restaura o tamanho padrão.
- Limite mínimo para cada painel.
- O segundo painel nunca fica menor que `min_second`.
- O primeiro painel mantém `min_first`; o segundo é limitado ao espaço
  disponível.
- Ocultar/mostrar o segundo painel preservando o tamanho atual.
- Cores e tema integrados ao CustomTkinter; aceita cores fixas ou tuplas
  `(light, dark)`.
- Callbacks `on_resize` e `on_reset`.
- Navegação por teclado na divisória: setas e `Home` (quando ela tem foco).
- Sem dependências além de `customtkinter`.

## API

### `CTkSplitPane(master, **options)`

| Opção | Padrão | Descrição |
|---|---|---|
| `orientation` | `"horizontal"` | `"horizontal"` ou `"vertical"`. |
| `initial` | `default` | Tamanho inicial do segundo painel. |
| `default` | `250` | Tamanho restaurado por `reset()`/duplo clique. |
| `min_first` | `120` | Tamanho mínimo do primeiro painel. |
| `min_second` | `120` | Tamanho mínimo do segundo painel. |
| `divider_width` | `10` | Espessura da divisória. |
| `grip` | `"dots"` | `"dots"`, `"line"` ou `"none"`. |
| `divider_color` | `("#d9d9d9", "#3a3a3a")` | Cor da divisória (str ou `(light, dark)`). |
| `grip_color` | `("#8a8a8a", "#9a9a9a")` | Cor dos pontinhos. |
| `hover_color` | `("#c8c8c8", "#4a4a4a")` | Cor da divisória com o mouse em cima. |
| `cursor` | automático | Cursor da divisória. |
| `on_resize` | `None` | Chamado com o novo tamanho do segundo painel. |
| `on_reset` | `None` | Chamado após um reset. |
| `first_pane_kwargs` | `None` | Opções extras para o `CTkFrame` do primeiro painel. |
| `second_pane_kwargs` | `None` | Opções extras para o `CTkFrame` do segundo painel. |

### Métodos

| Método | Descrição |
|---|---|
| `set_second_size(size)` | Define o tamanho do segundo painel (respeitando os limites). |
| `get_second_size()` | Retorna o tamanho atual do segundo painel. |
| `reset()` | Restaura o tamanho padrão. |
| `hide_second()` | Oculta o segundo painel e a divisória. |
| `show_second()` | Mostra o segundo painel na última posição. |
| `toggle_second()` | Alterna entre oculto e visível. |
| `set_default_size(size)` | Altera o tamanho padrão. |
| `set_min_second(size)` | Altera o mínimo do segundo painel. |
| `set_min_first(size)` | Altera o mínimo do primeiro painel. |
| `is_second_visible` | Propriedade booleana. |
| `first` / `second` | Frames internos onde o conteúdo deve ser criado. |
| `pane_a` / `pane_b` | Aliases de `first` / `second`. |

## Tema

As cores podem ser strings ou tuplas `(light, dark)`:

```python
CTkSplitPane(
    app,
    divider_color=("#e5e5e5", "#2b2b2b"),
    grip_color=("#808080", "#a0a0a0"),
    hover_color=("#cccccc", "#444444"),
)
```

O widget acompanha `ctk.set_appearance_mode("light"/"dark")` automaticamente.
As cores padrão são neutras; o consumidor pode passar a paleta do seu app.

## Desenvolvimento

```bash
git clone https://github.com/MikaelGois/ctk-split-pane.git
cd ctk-split-pane
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # Linux/macOS
pip install customtkinter
python examples/demo.py
python -m unittest discover -s tests -v
```

No Linux, os testes gráficos precisam de um display virtual:

```bash
xvfb-run -a python -m unittest discover -s tests -v
```

Publicação no PyPI: consulte [PUBLISHING.md](PUBLISHING.md).

## Licença

MIT. Consulte [LICENSE](LICENSE).
