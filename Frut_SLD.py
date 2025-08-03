import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import json
import pickle
import os
from pathlib import Path

class FrutSLDApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Frut_SLD - Orange/Pickle Inspector")
        self.file_data = None
        self.file_path = None
        self.file_type = None

        self.tree = ttk.Treeview(root, columns=("value",))
        self.tree.heading("#0", text="Key")
        self.tree.heading("value", text="Value")
        self.tree.column("value", width=400)
        self.tree.pack(fill=tk.BOTH, expand=True)

        self.tree.bind("<Double-1>", self.edit_value)

        menubar = tk.Menu(root)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Open", command=self.open_file)
        filemenu.add_command(label="Save As", command=self.save_file)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", command=root.quit)
        menubar.add_cascade(label="File", menu=filemenu)
        root.config(menu=menubar)

    def open_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Orange/Pickle/PIKL Files", "*.orange *.pickle *.pkl *.pikl")])
        if not file_path:
            return

        self.file_path = file_path
        ext = Path(file_path).suffix.lower()
        try:
            with open(file_path, "rb") as f:
                content = f.read()
                try:
                    self.file_data = json.loads(content.decode("utf-8"))
                    self.file_type = "json"
                except Exception:
                    self.file_data = pickle.loads(content)
                    self.file_type = "pickle"
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {e}")
            return

        self.refresh_tree()

    def save_file(self):
        if self.file_type == "json":
            ext = ".orange"
        else:
            ext = ".pikl"

        file_path = filedialog.asksaveasfilename(defaultextension=ext,
                                                 filetypes=[("JSON", "*.orange"), ("Pickle", "*.pikl")])
        if not file_path:
            return

        try:
            with open(file_path, "wb") as f:
                if self.file_type == "json":
                    f.write(json.dumps(self.file_data, indent=4).encode("utf-8"))
                else:
                    pickle.dump(self.file_data, f)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {e}")

    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        self.insert_items("", self.file_data)

    def insert_items(self, parent, value, path=()):
        if isinstance(value, dict):
            for k, v in value.items():
                node_id = self.tree.insert(parent, "end", text=str(k), values=(self.preview_value(v),))
                self.tree.item(node_id, tags=(json.dumps(path + (k,), ensure_ascii=False),))
                self.insert_items(node_id, v, path + (k,))
        elif isinstance(value, (list, tuple)):
            for i, v in enumerate(value):
                node_id = self.tree.insert(parent, "end", text=f"[{i}]", values=(self.preview_value(v),))
                self.tree.item(node_id, tags=(json.dumps(path + (i,), ensure_ascii=False),))
                self.insert_items(node_id, v, path + (i,))

    def preview_value(self, v):
        s = str(v)
        return s if len(s) < 80 else s[:77] + "..."

    def edit_value(self, event):
        item_id = self.tree.focus()
        if not item_id:
            return

        children = self.tree.get_children(item_id)
        if children:
            return

        x, y, width, height = self.tree.bbox(item_id, column="value")
        entry = tk.Entry(self.tree)
        entry.place(x=x, y=y, width=width, height=height)

        original_value = self.tree.item(item_id, "values")[0]
        entry.insert(0, original_value)
        entry.focus()

        def apply_edit(event=None):
            new_value = entry.get()
            path = json.loads(self.tree.item(item_id, "tags")[0])

            try:
                parsed_value = json.loads(new_value)
            except:
                parsed_value = new_value

            try:
                self.update_nested_value(self.file_data, path, parsed_value)
                self.refresh_tree()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to apply edit: {e}")
            finally:
                entry.destroy()

        def cancel_edit(event=None):
            entry.destroy()

        entry.bind("<Return>", apply_edit)
        entry.bind("<Escape>", cancel_edit)
        entry.bind("<FocusOut>", apply_edit)

    def update_nested_value(self, container, path, new_value):
        for i, key in enumerate(path[:-1]):
            if isinstance(container, (dict, list)):
                container = container[key]
            elif isinstance(container, tuple):
                container = list(container)
                container[key] = container[key]
        last_key = path[-1]

        if isinstance(container, dict):
            container[last_key] = new_value
        elif isinstance(container, list):
            container[last_key] = new_value
        elif isinstance(container, tuple):
            temp = list(container)
            temp[last_key] = new_value
            self.file_data = self.replace_nested_tuple(self.file_data, path, tuple(temp))

    def replace_nested_tuple(self, data, path, new_tuple):
        if not path:
            return new_tuple
        key = path[0]
        if isinstance(data, dict):
            data = data.copy()
            data[key] = self.replace_nested_tuple(data[key], path[1:], new_tuple)
            return data
        elif isinstance(data, list):
            data = data[:]
            data[key] = self.replace_nested_tuple(data[key], path[1:], new_tuple)
            return data
        elif isinstance(data, tuple):
            data = list(data)
            data[key] = self.replace_nested_tuple(data[key], path[1:], new_tuple)
            return tuple(data)
        return data

if __name__ == "__main__":
    root = tk.Tk()
    app = FrutSLDApp(root)
    root.mainloop()
