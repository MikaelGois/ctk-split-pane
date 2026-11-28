# Publicação

O `publish.yml` publica no PyPI quando uma **release do GitHub** é publicada.

## 1. Configurar o PyPI Trusted Publishing

No PyPI, em **Publishing** → **Add a new pending publisher**:

| Campo | Valor |
|---|---|
| PyPI Project Name | `ctk-split-pane` |
| Owner | `MikaelGois` |
| Repository name | `ctk-split-pane` |
| Workflow name | `publish.yml` |
| Environment name | `pypi` |

Não é necessário criar um token manualmente; o workflow usa OIDC.

## 2. Criar a release

```bash
cd ctk-split-pane
git tag v0.1.0
git push origin v0.1.0
```

Depois, no GitHub, crie uma release a partir da tag `v0.1.0` e publique.
O workflow `Publish to PyPI` roda e envia o pacote.

## 3. Alternativa manual

Se preferir publicar do computador:

```bash
python -m build
python -m twine check dist/*
python -m twine upload dist/*
```

Nesse caso, informe o token do PyPI no `twine` (não coloque o token no
repositório).

## Checklist antes da release

- [ ] `python -m unittest discover -s tests -v` passando.
- [ ] `README.md` atualizado se necessário.
- [ ] Versão no `pyproject.toml` e no `CHANGELOG.md` iguais.
- [ ] Build e `twine check` passando.
- [ ] Trusted publisher configurado no PyPI.
