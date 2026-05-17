# 🖥️ Come Lanciare la GUI di EffyAssistant

Semplice guida per avviare l'interfaccia grafica desktop.

---

## ⚡ Quick Start (1 minuto)

### Passo 1: Apri il terminale
Naviga nella cartella EffyAssistant:

```bash
cd C:\Users\MennE\Desktop\EffyAssistant
```

### Passo 2: Avvia la GUI
Digita:

```bash
python gui.py
```

### Passo 3: Guarda!
Una finestra si aprirà con l'interfaccia completa! 🎉

---

## 🎮 La GUI in Azione

La finestra mostrerà:

```
┌────────────────────────────────────────┐
│ 🎮 EffyAssistant - Macro Manager     │
│ Status: ● Ready                        │
├────────────────────────────────────────┤
│ [📋 Macros] [🎮 Commands] [📊 History]│
│                                        │
│ Macro List:        Macro Code:        │
│ - ciao             from uo_commands   │
│ - say_hello        import say         │
│ - uo_example       say("Ciao!")       │
│                    emote("waves")     │
│ [▶️ Execute] [✏️ Edit] [📁 New]      │
│                                        │
├────────────────────────────────────────┤
│ [🔄 Refresh] [📂 Open] [ℹ️ About]    │
└────────────────────────────────────────┘
```

---

## 🎯 Uso Immediato

### Esegui "Ciao" dalla GUI

1. **Apri GUI:**
   ```bash
   python gui.py
   ```

2. **Seleziona "ciao"** dalla lista a sinistra

3. **Clicca "▶️ Execute"** per eseguirlo

4. **Vedi il risultato** nel game!

5. **Controlla History** tab per i dettagli

---

## 📚 Le 4 Schede

### 1️⃣ Macros (Principale)
- Lista di tutte le macro
- Visualizza il codice
- Esegui con un click
- Crea nuove macro

### 2️⃣ UO Commands (Riferimento)
- Tutti i comandi disponibili
- Say, Attack, Move, Cast, ecc.
- Copia/incolla comandi
- Guida rapida

### 3️⃣ History (Tracking)
- Log di tutte le esecuzioni
- Timestamp
- Status (Success/Error)
- Cancella storico

### 4️⃣ Settings (Configurazione)
- Debug Mode
- AI Provider
- Max Macro Runtime
- Macro Directory
- About

---

## 🖱️ Bottoni Principali

| Bottone | Azione |
|---------|--------|
| ▶️ Execute | Esegui macro selezionata |
| ✏️ Edit | Apri editor per modificare |
| 📁 New | Crea nuova macro |
| 🔄 Refresh | Ricarica lista macro |
| 📂 Open | Apri cartella macros |
| 💾 Save | Salva settings |
| ℹ️ About | Info EffyAssistant |

---

## 🚀 Workflow Completo

### Passo 1: Avvia GUI
```bash
python gui.py
```

### Passo 2: Seleziona "ciao"
Clicca sulla macro "ciao" nella lista

### Passo 3: Vedi il codice
Leggi il codice a destra:
```python
say("Ciao a tutti!")
emote("waves hello")
whisper("Come state voi?")
```

### Passo 4: Esegui
Clicca "▶️ Execute"

### Passo 5: Risultato
In game vedrai il tuo personaggio dire "ciao"!

### Passo 6: Verifica
Nella scheda "History" vedrai:
```
[14:23:45] ciao: success
```

---

## 🎨 Personalizzazione

### Tema Scuro (Default)
La GUI viene con tema scuro elegante:
- Background: Nero (#1e1e1e)
- Testo: Grigio chiaro (#e0e0e0)
- Accenti: Viola (#9333ea)

### Cambia Colori
Apri `gui.py` e modifica:

```python
self.BG_COLOR = "#1e1e1e"        # Nero
self.FG_COLOR = "#e0e0e0"        # Grigio
self.ACCENT_COLOR = "#9333ea"    # Viola
self.SUCCESS_COLOR = "#10b981"   # Verde
self.ERROR_COLOR = "#ef4444"     # Rosso
```

---

## 🐛 Troubleshooting

### Problema: "ModuleNotFoundError: No module named 'tkinter'"

**Soluzione:** Tkinter è built-in con Python su Windows, ma se manca:

```bash
# Windows
python -m pip install tk --break-system-packages

# Mac
brew install python-tk@3.11

# Linux
sudo apt-get install python3-tk
```

### Problema: GUI non si apre

**Soluzione:**

1. Assicurati di essere nella cartella EffyAssistant
2. Controlla il Python path:
   ```bash
   python --version  # Deve essere 3.10+
   ```
3. Prova esecuzione diretta:
   ```bash
   python gui.py
   ```

### Problema: Macro non appaiono nella lista

**Soluzione:**

1. Salva i file `.py` nella cartella `macros/`
2. Clicca 🔄 Refresh nella GUI
3. Controlla estensione file (deve essere `.py`)

### Problema: "Macro executed but nothing happened in game"

**Checklist:**
- [ ] ClassicUO è aperto
- [ ] Sei in game (non in login)
- [ ] ClassicUO window è in focus (cliccato)
- [ ] Non sei in una dialog/menu

---

## 🎓 Prossimi Passi

1. ✅ Lanciare `python gui.py`
2. ✅ Eseguire la macro "ciao"
3. ✅ Vedere il risultato in game
4. ✅ Esplorare la scheda Commands
5. ✅ Leggere GUI_GUIDE.md per dettagli
6. ✅ Creare le tue macro custom
7. ✅ Automatizzare tutto!

---

## 🎮 Shortcut Tastiera

| Tasto | Azione |
|-------|--------|
| Ctrl+E | Execute (Esegui) |
| Ctrl+R | Refresh (Ricarica) |
| Ctrl+O | Open Folder (Apri cartella) |
| Alt+F4 | Close (Chiudi) |

---

## 📁 File Correlati

- `GUI_GUIDE.md` - Guida completa della GUI
- `gui.py` - Codice source della GUI
- `main.py` - Core EffyAssistant
- `uo_commands.py` - Libreria comandi UO
- `macros/` - Cartella macro

---

## 💡 Suggerimenti

**Suggerimento 1:** Tieni aperta la scheda History per monitorare le esecuzioni

**Suggerimento 2:** Usa 📂 Open per navigare rapidamente alla cartella macros

**Suggerimento 3:** Leggi UO Commands tab per una guida rapida ai comandi

**Suggerimento 4:** Salva sempre le settings dopo modifiche

**Suggerimento 5:** Crea un alias per lanciare GUI rapidamente

---

## 🎯 La GUI Rende Tutto Facile!

Non devi più ricordare comandi, tutto è click-based:

```
❌ Vecchio:     python macros/ciao.py
✅ Nuovo:       [Clicca GUI] → [Esegui] → Done!
```

---

**Buona fortuna!** 🖥️✨

La GUI di EffyAssistant ti rende il master del game automation! 🎮
