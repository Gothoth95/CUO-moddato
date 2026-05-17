# EffyAssistant

Assistente Python con client **ClassicUO** incluso e plugin **ClassicAssist** pronto per l’uso.

## Contenuto del repository

| Cartella / file | Descrizione |
|-----------------|-------------|
| `gui.py`, `uo_client.py` | Interfaccia e client protocollo verso il bridge |
| `macros/` | Macro di esempio |
| `ClassicUO/` | Client gioco (exe + `cuo.dll` + runtime) — **da caricare su GitHub** |
| `ClassicUO/Data/Plugins/ClassicAssist/` | Plugin ClassicAssist |
| `ClassicUO/Data/Plugins/EffyAssistant/` | Sorgente bridge EffyAssistant |
| `ClassicUO_Plugin/` | Sorgente C# del bridge |

## Primo avvio (Windows)

1. **Ultima Online** installato (percorso cartella client UO).
2. Copia la configurazione:
   ```text
   copy ClassicUO\settings.example.json ClassicUO\settings.json
   ```
   Modifica `ultimaonlinedirectory`, `ip`, `port` nel file.
3. **Plugin (prima di giocare):** doppio clic su `ClassicUO\Configura-Plugin.bat`  
   Spunta **ClassicAssist**, salva, poi avvia il gioco.
4. **ClassicUO:** `Avvia-ClassicUO.bat` oppure `ClassicUO\ClassicUO.exe`
5. **EffyAssistant GUI:** `python gui.py` (Python 3.10+)

## Script utili

- `scripts\package-github.ps1` — rigenera la cartella `ClassicUO\` dalla build locale ClassicUO-main.

## GitHub

Non committare `ClassicUO\settings.json` (contiene account). È già in `.gitignore`.

File grandi: `cuo.dll` (~17 MB) e dipendenze SDL/FNA sono inclusi nel repo per installazione “one-click”.  
Se GitHub rifiuta il push per dimensione, usa [Git LFS](https://git-lfs.com/) su `ClassicUO/*.dll`.

## Licenze

- **ClassicUO** — BSD-2-Clause (vedi upstream ClassicUO).
- **ClassicAssist** — rispetta la licenza del progetto ClassicAssist che distribuisci.
- **EffyAssistant** — codice in questa cartella: uso personale / come da te definito.
