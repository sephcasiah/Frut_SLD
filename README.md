# Frut_SLD

**Frut_SLD** is a graphical tool designed for viewing and editing structured data files used in PS3 development, including `.ORANGE`, `.PICKLE`, and `.PIKL` formats. Built with Tkinter, it offers a simple and intuitive interface for exploring complex data structures.

## Features

- Supports `.ORANGE` (JSON-based), `.PICKLE`, and `.PIKL` (binary pickle) files
- Tree-based viewer for navigating nested structures
- Inline editing of leaf values with type preservation (e.g., int, float, bool)
- Automatic detection of file format by content
- Preserves original format when saving
- Graceful error handling and file validation

## Usage

### Opening Files

1. Launch the application.
2. Use **File > Open** to load an `.ORANGE`, `.PICKLE`, or `.PIKL` file.
3. The file contents will appear in a tree structure.

### Editing

- Click on a value to edit it.
- Type your change and press **Enter** to confirm.
- Press **Escape** to cancel editing.
- Only leaf values (e.g., strings, numbers) are editable.

### Saving

- Use **File > Save** or **Save As** to write your changes.
- The file will be saved in its original format and extension.

## Requirements

- Python 3.8+
- No external dependencies (Tkinter is included with most Python installations)

## Notes

- Binary pickle files are handled securely with `pickle.load` from trusted sources only.
- Changes to nested tuple elements are supported with structure-aware updates.
- Large or complex values may benefit from a future popup editor feature.

## Development Plans

- Add support for other PS3-specific formats.
- Extend editing capabilities to lists and dictionaries via popup editors.
- Optional JSON linting for `.ORANGE` files.

## License

This project is released under the MIT License.

---

**Frut_SLD** is part of a broader set of PS3 reverse engineering and tooling efforts.
