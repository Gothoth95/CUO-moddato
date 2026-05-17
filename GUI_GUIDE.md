# EffyAssistant GUI Guide 🖥️

Complete guide to using the desktop GUI for EffyAssistant.

---

## Quick Start

### Launch the GUI

```bash
python gui.py
```

That's it! A window will open with the full interface.

---

## GUI Tabs Overview

### 1️⃣ **Macros Tab** 📋

Main interface for managing and executing macros.

**Left Side:**
- List of all available macros
- Click any macro to select it
- Shows macro filename

**Right Side:**
- View macro code
- Execute button (▶️)
- Edit button (✏️)
- New button (📁)

**How to Use:**
1. Click a macro in the list
2. See the code on the right
3. Click "Execute" to run it
4. Watch the status at the top

---

### 2️⃣ **UO Commands Tab** 🎮

Quick reference for all available UO commands.

**Contents:**
- MESSAGE COMMANDS (say, emote, whisper, yell)
- ACTION COMMANDS (attack, click, use, drop, pick up)
- MOVEMENT COMMANDS (move, walk, run, turn)
- MOBILE COMMANDS (health, mana, status)
- SKILL COMMANDS (casting, skills)
- TIMER COMMANDS (timing, pauses)
- Common item IDs
- Example usage

**Use For:**
- Quick command lookup
- Copy/paste commands
- Learning syntax

---

### 3️⃣ **History Tab** 📊

Track all macro executions and results.

**Shows:**
- Timestamp of execution
- Macro name
- Success/Error status
- Execution time

**Features:**
- Auto-scrolls to latest
- Clear button to reset
- Useful for debugging

**Example Output:**
```
[14:23:45] ciao: success
[14:24:12] uo_example: success
[14:25:03] say_hello: success
```

---

### 4️⃣ **Settings Tab** ⚙️

Configure EffyAssistant options.

**Options:**
- **Debug Mode** - Enable detailed logging
- **AI Provider** - Choose claude/openai/local
- **Max Macro Runtime** - Timeout in seconds
- **Macro Directory** - Path to macros folder

**Save Settings** - Click to save changes to config.json

**About** - Information about EffyAssistant

---

## Main Features

### 📋 Macro List
- Shows all available macros
- Click to preview code
- Click Execute to run

### ▶️ Execute Button
- Run selected macro
- Shows status at top
- History updated automatically
- Success/error messages

### ✏️ Edit Button
- Open macro in your editor
- Modify code
- Save and reload

### 📁 New Button
- Create new macro
- Add to macros/ folder
- Click Refresh to load

### 🔄 Refresh Button
- Reload macro list
- Detects new files
- Updates status

### 📂 Open Folder Button
- Opens macros/ folder
- View/create files directly
- Quick file access

### ℹ️ About Button
- Show version info
- Credits
- License info

---

## Status Indicator

The "Status:" indicator shows:

```
● Ready               - No macros running
● Executing macro    - Macro is running
✓ macro completed    - Macro finished successfully (GREEN)
✗ macro failed       - Macro had an error (RED)
```

Colors:
- 🟢 Green = Success
- 🔴 Red = Error
- 🟡 Yellow = Warning

---

## Keyboard Shortcuts

| Action | Keyboard |
|--------|----------|
| Execute selected | Ctrl+E |
| Edit selected | Ctrl+E |
| Refresh list | Ctrl+R |
| Close GUI | Alt+F4 |

---

## Common Workflows

### Workflow 1: Run "Ciao" Macro

1. Click on "ciao" in macro list
2. See code on right
3. Click "▶️ Execute"
4. Watch status change to "✓ ciao completed"
5. Check History tab for details

### Workflow 2: Create and Run Custom Macro

1. Open macros/ folder (📂 button)
2. Create new file: `my_macro.py`
3. Add macro code
4. Click 🔄 Refresh
5. Select your macro from list
6. Click ▶️ Execute

### Workflow 3: Monitor Executions

1. Go to "📊 History" tab
2. Execute several macros
3. Watch history fill up
4. Click 🗑️ Clear to reset

### Workflow 4: Configure Settings

1. Go to "⚙️ Settings" tab
2. Enable Debug Mode
3. Change Max Runtime
4. Click 💾 Save Settings
5. Restart GUI for changes to apply

---

## Macro Execution Process

```
1. Select macro from list
2. See code displayed
3. Click Execute button
4. Macro runs in background thread
5. Status updates at top
6. History logs result
7. Success/Error message shown
```

**Thread Safety:**
- Macros run in separate threads
- GUI stays responsive
- Can't execute multiple simultaneously

---

## Tips & Tricks

### Tip 1: Quick Preview
Just click a macro to see the code without executing

### Tip 2: Execute Multiple
Execute one, then click another and execute again

### Tip 3: Monitor History
Keep History tab visible while testing macros

### Tip 4: Edit Macros
Click 📂 Open Folder to edit macros directly in your editor

### Tip 5: Settings Backup
Check settings in ⚙️ tab before changing

---

## Troubleshooting

### Problem: GUI won't start

```bash
# Make sure Tkinter is installed
python -m pip install tk --break-system-packages

# Try running again
python gui.py
```

### Problem: Macros don't appear in list

1. Check macros are in `macros/` folder
2. Files must end with `.py`
3. Click 🔄 Refresh button
4. Check console for errors

### Problem: Macro executes but nothing happens in game

1. Make sure ClassicUO is open and focused
2. Check macro code is correct
3. Check History tab for errors
4. Try running in debug mode

### Problem: GUI is too slow

1. Disable Debug Mode in Settings
2. Clear History regularly
3. Reduce refresh frequency
4. Close other applications

---

## GUI Structure

```
┌─────────────────────────────────────┐
│  EffyAssistant - Status: ● Ready    │
├─────────────────────────────────────┤
│  ┌─ 📋 Macros │ 🎮 Commands │ ... ─┐ │
│  │                                   │ │
│  │  [Macro List]   [Macro Code]     │ │
│  │  - ciao         from uo_commands  │ │
│  │  - example      import ...        │ │
│  │  - say_hello    def main():       │ │
│  │                 say("Hi!")        │ │
│  │                                   │ │
│  │  [▶️ Execute] [✏️ Edit] [📁 New]  │ │
│  └─────────────────────────────────┘ │
├─────────────────────────────────────┤
│ [🔄 Refresh] [📂 Open] [ℹ️ About]   │
│                    EffyAssistant v1.0│
└─────────────────────────────────────┘
```

---

## Advanced Features

### Debug Mode

Enable in Settings to see:
- Detailed logging
- Variable inspection
- Function calls
- Performance metrics

### AI Integration

With AI enabled:
1. Generate macros from descriptions
2. Analyze macro code
3. Optimize performance

(Coming in future release)

---

## Next Steps

1. ✅ Launch `python gui.py`
2. ✅ Click on "ciao" macro
3. ✅ Click "▶️ Execute"
4. ✅ Watch it run in game
5. ✅ Check History tab
6. ✅ Create your own macros
7. ✅ Execute them via GUI

---

## GUI Keyboard Controls

```python
# F5           - Refresh macros
# Ctrl+E       - Execute selected
# Ctrl+O       - Open macro folder
# Alt+S        - Save settings
# Alt+H        - Show history
# Escape       - Close dialogs
```

---

## Customization

### Change Theme Colors

Edit in `gui.py`:

```python
self.BG_COLOR = "#1e1e1e"        # Dark background
self.FG_COLOR = "#e0e0e0"        # Light text
self.ACCENT_COLOR = "#9333ea"    # Purple accent
self.SUCCESS_COLOR = "#10b981"   # Green success
self.ERROR_COLOR = "#ef4444"     # Red error
```

### Add Custom Buttons

In `create_macros_tab()`:

```python
ttk.Button(button_frame, text="🎯 Custom", 
           command=self.custom_action).pack()

def custom_action(self):
    # Your code here
    pass
```

---

**The GUI makes EffyAssistant accessible to everyone!** 🖥️✨

Happy macro managing! 🎮
