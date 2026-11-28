# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.2.0] - 2026-11-28

### Added

- `flex` option to choose which pane takes the remaining space
  (`"first"` or `"second"`).
- `hide_first()`, `show_first()` and `toggle_first()`.
- `is_first_visible` property.
- `get_first_size()`, `set_first_size()`, `get_fixed_size()` and
  `set_fixed_size()`.
- Tests for both flex modes, horizontal and vertical, including hide/show.

### Changed

- `initial` and `default` now refer to the fixed pane. With the default
  `flex="first"` the fixed pane is still the second pane, so existing code
  keeps its behavior.
- `on_resize` receives the fixed-pane size.

## [0.1.0] - 2026-11-28

### Added

- `CTkSplitPane` widget for CustomTkinter.
- Horizontal and vertical orientation.
- Draggable divider with three grip dots.
- Double-click reset.
- Minimum sizes for both panes.
- Hide/show the second pane while preserving its size.
- Dark/light theme support.
- `on_resize` and `on_reset` callbacks.
- Tests and a demo application.
