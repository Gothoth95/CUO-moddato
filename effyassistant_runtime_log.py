"""
Log di sessione EffyAssistant: crea un file .txt nella cartella del progetto
e duplica stdout/stderr + eccezioni non gestite + logging Python.

Chiamare install_runtime_logging() all'inizio di gui.py / main.py / qualsiasi entrypoint.
"""

from __future__ import annotations

import atexit
import datetime
import logging
import sys
import traceback
from pathlib import Path
from typing import Optional, TextIO


class _Tee:
    """Scrive su più stream (es. console + file)."""

    __slots__ = ("_streams",)

    def __init__(self, *streams: TextIO):
        self._streams = streams

    def write(self, data: str) -> int:
        if not data:
            return 0
        n = len(data)
        for s in self._streams:
            try:
                s.write(data)
                s.flush()
            except Exception:
                pass
        return n

    def flush(self) -> None:
        for s in self._streams:
            try:
                s.flush()
            except Exception:
                pass

    def isatty(self) -> bool:
        for s in self._streams:
            try:
                if hasattr(s, "isatty") and s.isatty():
                    return True
            except Exception:
                pass
        return False


_log_file_handle: Optional[TextIO] = None
_log_path: Optional[Path] = None
_installed = False


def get_log_path() -> Optional[Path]:
    return _log_path


def install_runtime_logging(base_dir: Optional[Path] = None) -> Path:
    """
    Crea EffyAssistant_YYYY-MM-DD_HH-MM-SS.log.txt nella cartella EffyAssistant,
    configura logging root, tee su stdout/stderr, excepthook.
    """
    global _log_file_handle, _log_path, _installed

    if _installed and _log_path is not None:
        return _log_path

    if base_dir is None:
        base_dir = Path(__file__).resolve().parent
    base_dir = Path(base_dir)

    ts = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    _log_path = base_dir / f"EffyAssistant_{ts}.log.txt"

    _log_file_handle = open(_log_path, "a", encoding="utf-8", errors="replace", buffering=1)

    banner = (
        f"\n{'=' * 72}\n"
        f"EffyAssistant — log sessione\n"
        f"Avvio: {datetime.datetime.now().isoformat(timespec='seconds')}\n"
        f"Python: {sys.version}\n"
        f"Eseguibile: {sys.executable}\n"
        f"Cwd: {Path.cwd()}\n"
        f"Argv: {sys.argv}\n"
        f"File log: {_log_path}\n"
        f"{'=' * 72}\n\n"
    )
    _log_file_handle.write(banner)
    _log_file_handle.flush()

    root = logging.getLogger()
    root.handlers.clear()
    root.setLevel(logging.DEBUG)

    fh = logging.FileHandler(_log_path, encoding="utf-8", errors="replace")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
    )
    root.addHandler(fh)

    logging.captureWarnings(True)

    # Tee stdout / stderr → file + originale
    sys.stdout = _Tee(sys.__stdout__, _log_file_handle)  # type: ignore[assignment]
    sys.stderr = _Tee(sys.__stderr__, _log_file_handle)  # type: ignore[assignment]

    def _excepthook(exc_type, exc_value, exc_tb):
        text = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        try:
            _log_file_handle.write("\n*** ECCEZIONE NON GESTITA ***\n")
            _log_file_handle.write(text)
            _log_file_handle.flush()
        except Exception:
            pass
        try:
            sys.__stderr__.write(text)
        except Exception:
            pass

    sys.excepthook = _excepthook

    try:
        import threading

        def _thread_excepthook(args: threading.ExceptHookArgs):
            text = "".join(
                traceback.format_exception(
                    args.exc_type, args.exc_value, args.exc_traceback
                )
            )
            try:
                _log_file_handle.write("\n*** ECCEZIONE IN THREAD ***\n")
                _log_file_handle.write(text)
                _log_file_handle.flush()
            except Exception:
                pass
            try:
                sys.__stderr__.write(text)
            except Exception:
                pass

        threading.excepthook = _thread_excepthook
    except Exception:
        pass

    def _on_exit():
        global _installed, _log_file_handle
        try:
            sys.stdout = sys.__stdout__
            sys.stderr = sys.__stderr__
        except Exception:
            pass
        try:
            if _log_file_handle:
                _log_file_handle.write(
                    f"\n=== Fine sessione {datetime.datetime.now().isoformat(timespec='seconds')} ===\n"
                )
                _log_file_handle.flush()
                _log_file_handle.close()
        except Exception:
            pass
        _log_file_handle = None
        _installed = False

    atexit.register(_on_exit)
    _installed = True

    logging.getLogger("effyassistant").info("Runtime logging attivo: %s", _log_path)
    return _log_path

