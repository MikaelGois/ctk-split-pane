# Publishing

`publish.yml` publishes to PyPI when a **GitHub release** is published.

## 1. Configure PyPI Trusted Publishing

On PyPI, go to **Publishing** → **Add a new pending publisher**:

| Field | Value |
|---|---|
| PyPI Project Name | `ctk-split-pane` |
| Owner | `MikaelGois` |
| Repository name | `ctk-split-pane` |
| Workflow name | `publish.yml` |
| Environment name | `pypi` |

No manual token is required; the workflow uses OIDC.

## 2. Create the release

```bash
cd ctk-split-pane
git tag v0.2.0
git push origin v0.2.0
```

Then create and publish a GitHub release from tag `v0.2.0`.
The **Publish to PyPI** workflow runs and uploads the package.

## 3. Manual alternative

```bash
python -m build
python -m twine check dist/*
python -m twine upload dist/*
```

In this case, provide the PyPI token to `twine` (do not commit the token).

## Pre-release checklist

- [ ] `python -m unittest discover -s tests -v` passes.
- [ ] `README.md` is up to date.
- [ ] Version in `pyproject.toml` and `CHANGELOG.md` match.
- [ ] Build and `twine check` pass.
- [ ] Trusted publisher configured on PyPI.
