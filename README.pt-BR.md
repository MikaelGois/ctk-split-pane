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
    flex="first",               # "first" ou "second"
    initial=280,                # tamanho inicial do painel fixo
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

### Sidebar fixa

Use `flex="second"` quando o primeiro painel deve ficar fixo e o segundo deve
ocupar o restante:

```python
split = CTkSplitPane(
    app,
    flex="second",
    initial=220,
    default=220,
    min_first=180,
    min_second=500,
)
split.pack(fill="both", expand=True)

sidebar = ctk.CTkFrame(split.first)
sidebar.pack(fill="both", expand=True)

conteudo = ctk.CTkFrame(split.second)
conteudo.pack(fill="both", expand=True)
```

## Recursos

- Orientação horizontal e vertical.
- Escolha de qual painel flexiona: `flex="first"` (padrão) ou `flex="second"`.
- Divisória arrastável.
- Três pontinhos verticais (ou horizontais) como indicador visual.
- Cursor de redimensionamento.
- Duplo clique restaura o tamanho padrão do painel fixo.
- Limite mínimo para cada painel.
- O painel fixo nunca fica menor que o seu mínimo.
- O painel flexível é limitado ao espaço disponível.
- Ocultar/mostrar qualquer um dos painéis preservando o tamanho atual.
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
| `flex` | `"first"` | Qual painel ocupa o restante: `"first"` ou `"second"`. |
| `initial` | `default` | Tamanho inicial do painel fixo. |
| `default` | `250` | Tamanho do painel fixo restaurado por `reset()`/duplo clique. |
| `min_first` | `120` | Tamanho mínimo do primeiro painel. |
| `min_second` | `120` | Tamanho mínimo do segundo painel. |
| `divider_width` | `10` | Espessura da divisória. |
| `grip` | `"dots"` | `"dots"`, `"line"` ou `"none"`. |
| `divider_color` | `("#d9d9d9", "#3a3a3a")` | Cor da divisória (str ou `(light, dark)`). |
| `grip_color` | `("#8a8a8a", "#9a9a9a")` | Cor dos pontinhos. |
| `hover_color` | `("#c8c8c8", "#4a4a4a")` | Cor da divisória com o mouse em cima. |
| `cursor` | automático | Cursor da divisória. |
| `on_resize` | `None` | Chamado com o novo tamanho do painel fixo. |
| `on_reset` | `None` | Chamado após um reset. |
| `first_pane_kwargs` | `None` | Opções extras para o `CTkFrame` do primeiro painel. |
| `second_pane_kwargs` | `None` | Opções extras para o `CTkFrame` do segundo painel. |

### Métodos

| Método | Descrição |
|---|---|
| `set_first_size(size)` | Define o tamanho do primeiro painel (respeitando os limites). |
| `set_second_size(size)` | Define o tamanho do segundo painel (respeitando os limites). |
| `set_fixed_size(size)` | Define diretamente o tamanho do painel fixo. |
| `get_first_size()` | Retorna o tamanho atual do primeiro painel. |
| `get_second_size()` | Retorna o tamanho atual do segundo painel. |
| `get_fixed_size()` | Retorna o tamanho do painel fixo. |
| `reset()` | Restaura o tamanho padrão do painel fixo. |
| `hide_first()` / `show_first()` / `toggle_first()` | Oculta/mostra o primeiro painel. |
| `hide_second()` / `show_second()` / `toggle_second()` | Oculta/mostra o segundo painel. |
| `set_default_size(size)` | Altera o tamanho padrão do painel fixo. |
| `set_min_second(size)` | Altera o mínimo do segundo painel. |
| `set_min_first(size)` | Altera o mínimo do primeiro painel. |
| `is_first_visible` / `is_second_visible` | Propriedades booleanas. |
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
python examples/sidebar_demo.py
python -m unittest discover -s tests -v
```

No Linux, os testes gráficos precisam de um display virtual:

```bash
xvfb-run -a python -m unittest discover -s tests -v
```

Publicação no PyPI: consulte [PUBLISHING.md](https://github.com/MikaelGois/ctk-split-pane/blob/main/PUBLISHING.md).

## Licença

MIT. Consulte [LICENSE](https://github.com/MikaelGois/ctk-split-pane/blob/main/LICENSE).
