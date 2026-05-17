"""
EffyAssistant — GUI (tkinter).
All'avvio crea un file di log nella stessa cartella (vedi effyassistant_runtime_log).
"""

from __future__ import annotations

import logging
import subprocess
import sys
from pathlib import Path

# Log su file PRIMA di qualsiasi altra cosa
from effyassistant_runtime_log import get_log_path, install_runtime_logging

install_runtime_logging(Path(__file__).resolve().parent)
log = logging.getLogger("gui")

BASE = Path(__file__).resolve().parent
MACROS_DIR = BASE / "macros"


def _list_macros() -> list[Path]:
    if not MACROS_DIR.is_dir():
        return []
    return sorted(MACROS_DIR.glob("*.py"))


def main() -> None:
    log.info("Avvio GUI EffyAssistant (log: %s)", get_log_path())

    try:
        import tkinter as tk
        from tkinter import messagebox, scrolledtext, ttk
    except ImportError as e:
        log.exception("Tkinter non disponibile: %s", e)
        print("ERRORE: tkinter non disponibile. Su Windows di solito è incluso in Python.", file=sys.__stderr__)
        sys.exit(1)

    root = tk.Tk()
    root.title("EffyAssistant — Macro Manager")
    root.geometry("900x620")
    root.minsize(640, 480)

    status_var = tk.StringVar(value="Pronto")
    ttk.Label(root, textvariable=status_var, anchor="w").pack(fill="x", padx=8, pady=4)

    nb = ttk.Notebook(root)
    nb.pack(fill="both", expand=True, padx=8, pady=4)

    # --- Tab Macros ---
    tab_macros = ttk.Frame(nb)
    nb.add(tab_macros, text="Macros")

    paned = ttk.PanedWindow(tab_macros, orient=tk.HORIZONTAL)
    paned.pack(fill="both", expand=True)

    left = ttk.Frame(paned, width=220)
    right = ttk.Frame(paned)
    paned.add(left, weight=0)
    paned.add(right, weight=1)

    listbox = tk.Listbox(left, exportselection=False)
    listbox.pack(fill="both", expand=True, padx=4, pady=4)

    code_box = scrolledtext.ScrolledText(right, wrap="word", font=("Consolas", 10))
    code_box.pack(fill="both", expand=True, padx=4, pady=4)

    history_box = scrolledtext.ScrolledText(tab_macros, height=8, wrap="word", font=("Consolas", 9))
    history_box.pack(fill="x", padx=8, pady=(0, 4))

    def refresh_list() -> None:
        listbox.delete(0, tk.END)
        for p in _list_macros():
            listbox.insert(tk.END, p.name)
        log.info("Lista macro aggiornata (%d file)", listbox.size())
        status_var.set(f"Macro caricate: {listbox.size()}")

    def on_select(_event=None) -> None:
        sel = listbox.curselection()
        if not sel:
            return
        name = listbox.get(sel[0])
        path = MACROS_DIR / name
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            text = f"(errore lettura file: {e})"
            log.exception("Lettura macro fallita: %s", path)
        code_box.delete("1.0", tk.END)
        code_box.insert("1.0", text)
        log.debug("Selezionata macro: %s", name)

    def append_history(line: str) -> None:
        history_box.insert(tk.END, line + "\n")
        history_box.see(tk.END)
        log.info(line)

    def run_macro() -> None:
        sel = listbox.curselection()
        if not sel:
            messagebox.showwarning("EffyAssistant", "Seleziona una macro dalla lista.")
            return
        name = listbox.get(sel[0])
        path = MACROS_DIR / name
        status_var.set(f"Esecuzione: {name} …")
        log.info("Esecuzione macro subprocess: %s", path)
        append_history(f"--- Eseguo {name} ---")
        try:
            r = subprocess.run(
                [sys.executable, str(path)],
                cwd=str(BASE),
                capture_output=True,
                text=True,
                timeout=120,
                encoding="utf-8",
                errors="replace",
            )
            if r.stdout:
                append_history(r.stdout.rstrip())
                log.info("stdout macro:\n%s", r.stdout)
            if r.stderr:
                append_history("[stderr]\n" + r.stderr.rstrip())
                log.warning("stderr macro:\n%s", r.stderr)
            append_history(f"--- Exit code: {r.returncode} ---")
            status_var.set("Completato" if r.returncode == 0 else f"Errore (code {r.returncode})")
        except subprocess.TimeoutExpired:
            log.error("Timeout esecuzione macro %s", name)
            append_history("!!! TIMEOUT (120s)")
            status_var.set("Timeout")
        except Exception as e:
            log.exception("Esecuzione macro fallita")
            append_history(f"!!! ERRORE: {e}")
            status_var.set("Errore")
            messagebox.showerror("EffyAssistant", str(e))

    listbox.bind("<<ListboxSelect>>", on_select)

    btn_row = ttk.Frame(tab_macros)
    btn_row.pack(fill="x", padx=8, pady=4)
    ttk.Button(btn_row, text="▶ Esegui", command=run_macro).pack(side="left", padx=2)
    ttk.Button(btn_row, text="↻ Aggiorna lista", command=refresh_list).pack(side="left", padx=2)
    def open_macros_folder() -> None:
        import os
        import subprocess

        p = str(MACROS_DIR)
        try:
            if sys.platform == "win32":
                os.startfile(p)
            elif sys.platform == "darwin":
                subprocess.run(["open", p], check=False)
            else:
                subprocess.run(["xdg-open", p], check=False)
        except Exception as e:
            log.exception("Apertura cartella macros: %s", e)
            messagebox.showerror("EffyAssistant", str(e))

    ttk.Button(btn_row, text="📂 Apri cartella macros", command=open_macros_folder).pack(
        side="left", padx=2
    )

    # --- Tab Info ---
    tab_info = ttk.Frame(nb)
    nb.add(tab_info, text="Log file")
    info = scrolledtext.ScrolledText(tab_info, wrap="word", font=("Consolas", 9))
    info.pack(fill="both", expand=True, padx=8, pady=8)
    lp = get_log_path()
    info.insert("1.0", f"Percorso file di log di questa sessione:\n{lp}\n\n")
    info.insert(tk.END, "Tutto stdout/stderr e le eccezioni vengono duplicati anche qui.\n")

    refresh_list()
    if listbox.size() > 0:
        listbox.selection_set(0)
        on_select()

    log.info("GUI mainloop avviato")
    root.mainloop()
    log.info("GUI chiusa")


if __name__ == "__main__":
    main()
