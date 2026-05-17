# UO Protocol Client - Direct Game Control 🎮

Complete documentation for the UO Protocol Client that directly controls ClassicUO.

---

## Overview

The **UO Protocol Client** is a system that allows Python scripts to directly control Ultima Online via the **EffyAssistantBridge** plugin running in ClassicUO.

### Architecture:

```
ClassicUO Game Client
    ↓ (plugin)
EffyAssistantBridge (C#)
    ↓ (IPC socket on port 5555)
uo_client.py (Python)
    ↓
Your Python Macros
```

---

## Requirements

### To Use the Client:

1. **ClassicUO** - Running with plugin support
2. **EffyAssistantBridge.dll** - Installed in ClassicUO plugins folder
3. **Python 3.10+** - Running EffyAssistant
4. **Active UO Connection** - Logged into game server

### To Develop the Plugin:

1. **Visual Studio 2019+** - C# development
2. **.NET Framework 4.8+** - For ClassicUO
3. **ClassicUO Source** - To reference assemblies

---

## Installation

### Step 1: Compile the Plugin (C#)

```bash
# Visual Studio
1. Open EffyAssistantBridge.cs as project
2. Build → Build Solution
3. Copy .dll to ClassicUO/Plugins/ folder
```

Or use provided compiled DLL:
```bash
Copy EffyAssistantBridge.dll to:
C:\Users\[YourUser]\AppData\Local\ClassicUO\Plugins\
```

### Step 2: Enable Plugin in ClassicUO

1. Open ClassicUO
2. Settings → Plugins
3. Enable "EffyAssistantBridge"
4. Restart ClassicUO

### Step 3: Verify Connection

```bash
cd C:\Users\MennE\Desktop\EffyAssistant
python uo_client.py
```

Should output:
```
✓ Connected to ClassicUO plugin!
```

---

## Quick Start

### Connect and Control:

```python
from uo_client import UOClient

# Create client
client = UOClient()

# Connect to plugin
if client.connect():
    print("✓ Connected!")

    # Say something
    client.say("Ciao a tutti!")

    # Check health
    hp = client.get_hp()
    print(f"Health: {hp}")

    # Move
    client.move("north")

    # Disconnect
    client.disconnect()
else:
    print("✗ Failed to connect")
```

---

## API Reference

### Connection Methods

```python
client = UOClient()                    # Create client
client.connect()                       # Connect to plugin → bool
client.disconnect()                    # Close connection
client.ensure_connected()              # Reconnect if needed → bool
```

### Message Commands

```python
client.say("message")                  # Chat message
client.emote("waves")                  # Perform emote
client.whisper("message")              # Whisper
client.yell("message")                 # Broadcast
```

### Action Commands

```python
client.attack(0x00001234)              # Attack target (by serial)
client.use_object(0x00005678)          # Use item
client.cast("Heal", 0)                 # Cast spell (0 = self)
client.move("north")                   # Move in direction
```

### Status Commands

```python
status = client.get_status()           # Get all stats → dict
hp = client.get_hp()                   # Current HP → int
max_hp = client.get_max_hp()           # Max HP → int
mana = client.get_mana()               # Current mana → int
is_alive = client.is_alive()           # Check alive → bool

x, y, z = client.get_position()        # Get coordinates → tuple
health_pct = client.health_percent()   # Health 0-100 → float
mana_pct = client.mana_percent()       # Mana 0-100 → float
```

### Alias Commands

```python
client.create_alias("enemy", 0x00001234)  # Create alias
serial = client.get_alias("enemy")        # Get alias serial
```

### Utility

```python
client.wait(1000)                      # Wait 1000ms
```

---

## Status Dictionary

`get_status()` returns:

```python
{
    'player': 0x00001234,              # Serial
    'x': 100,                          # X coordinate
    'y': 200,                          # Y coordinate
    'z': 0,                            # Z coordinate
    'hp': 75,                          # Current HP
    'maxhp': 100,                      # Max HP
    'mana': 40,                        # Current mana
    'maxmana': 50,                     # Max mana
}
```

---

## Examples

### Example 1: Simple Greeting

```python
from uo_client import UOClient

client = UOClient()
if client.connect():
    client.say("Hello world!")
    client.emote("waves")
    client.disconnect()
```

### Example 2: Health Management

```python
from uo_client import UOClient

client = UOClient()
client.connect()

while True:
    hp = client.get_hp()
    max_hp = client.get_max_hp()

    if hp < max_hp * 0.5:
        print("Health low! Using potion...")
        client.say("Healing...")
        # Use healing potion
    else:
        print(f"Health: {hp}/{max_hp}")

    client.wait(2000)
```

### Example 3: Combat Loop

```python
from uo_client import UOClient
import time

client = UOClient()
client.connect()

enemy_serial = 0x00001234

# Attack
client.attack(enemy_serial)

# Combat loop
while client.is_alive():
    hp = client.get_hp()
    health_pct = client.health_percent()

    print(f"HP: {hp} ({health_pct:.1f}%)")

    # Retreat if low health
    if health_pct < 25:
        client.move("north")
        break

    time.sleep(2)

client.disconnect()
```

### Example 4: Spell Casting

```python
from uo_client import UOClient

client = UOClient()
client.connect()

mana = client.get_mana()

if mana >= 20:
    # Cast Heal on self
    client.cast("Heal", 0)
    client.wait(3000)

    # Check new mana
    new_mana = client.get_mana()
    print(f"Mana used: {mana - new_mana}")

client.disconnect()
```

### Example 5: Movement Route

```python
from uo_client import UOClient

client = UOClient()
client.connect()

# Define route
route = ["north", "north", "east", "south", "west"]

for direction in route:
    client.move(direction)
    client.wait(1000)

client.disconnect()
```

---

## Plugin Details (C#)

### EffyAssistantBridge.cs

**Features:**
- TCP socket server on port 5555
- Async connection handling
- Command processing
- Game state tracking

**Main Methods:**
- `Initialize()` - Start server
- `SendCommand(string)` - Process command
- `Say(string)` - Chat message
- `Attack(uint)` - Attack
- `Move(Direction)` - Movement
- `Cast(string, uint)` - Spellcasting
- `Shutdown()` - Cleanup

**Command Format:**
```
action|param1|param2|...
```

Examples:
```
say|Hello world!
attack|4294967295
move|north
cast|Heal|0
get_status|
```

---

## Troubleshooting

### "Cannot connect to plugin"

**Solution:**
1. Check ClassicUO is running
2. Verify plugin is installed: `ClassicUO/Plugins/EffyAssistantBridge.dll`
3. Check plugin is enabled in ClassicUO settings
4. Verify you're logged into game
5. Check firewall allows localhost:5555

### "Connection established but commands don't work"

**Solution:**
1. Verify game is active (not alt-tabbed)
2. Check you're not in a dialog/menu
3. Enable debug logging to see errors
4. Restart ClassicUO and plugin

### "Plugin crashes ClassicUO"

**Solution:**
1. Disable plugin
2. Update ClassicUO to latest version
3. Recompile plugin against latest assemblies
4. Check for .NET Framework issues

### "Commands are delayed/slow"

**Solution:**
1. Check network latency (ping)
2. Reduce wait times between commands
3. Check CPU/RAM usage
4. Restart plugin/client

---

## Security Considerations

⚠️ **Important:**

1. **Network Access** - Server listens on localhost only (not exposed)
2. **Authentication** - No built-in auth (add if needed)
3. **Input Validation** - Plugin validates command format
4. **Script Safety** - Scripts run with game client permissions

### If Opening to Network:

```csharp
// SECURITY WARNING: DO NOT DO THIS IN PRODUCTION
// Current code: IPAddress.Loopback (localhost only)
_server = new TcpListener(IPAddress.Loopback, 5555);  // SAFE ✓

// Dangerous: Exposes to network
_server = new TcpListener(IPAddress.Any, 5555);       // UNSAFE ✗
```

---

## Advanced Usage

### Custom Commands

Add to plugin and macro:

```csharp
// In C# plugin
case "my_command":
    MyCustomAction(parts[1]);
    return "ok";

public void MyCustomAction(string param)
{
    // Your code
}
```

```python
# In Python macro
response = client.send_command("my_command|param")
```

### Asynchronous Operations

```python
import asyncio
import socket

async def async_command(cmd):
    # Create async socket
    reader, writer = await asyncio.open_connection('127.0.0.1', 5555)
    writer.write(cmd.encode())
    response = await reader.read(1024)
    writer.close()
    return response.decode()

# Usage
result = asyncio.run(async_command("say|Hello"))
```

### Macro Queueing

```python
from uo_client import UOClient
from queue import Queue
import threading

client = UOClient()
command_queue = Queue()

def process_commands():
    while True:
        cmd = command_queue.get()
        if cmd is None:
            break
        client.send_command(cmd)

# Start processing thread
thread = threading.Thread(target=process_commands)
thread.start()

# Queue commands
command_queue.put("say|Hello")
command_queue.put("emote|waves")

# Cleanup
command_queue.put(None)
thread.join()
```

---

## Next Steps

1. ✅ Compile/install EffyAssistantBridge.dll
2. ✅ Enable plugin in ClassicUO
3. ✅ Test: `python uo_client.py`
4. ✅ Run examples: `python macros/uo_direct_example.py`
5. ✅ Create your own macros using uo_client
6. ✅ Automate your game!

---

## File Reference

| File | Purpose |
|------|---------|
| `EffyAssistantBridge.cs` | C# plugin source |
| `uo_client.py` | Python client library |
| `macros/uo_direct_example.py` | Example macros |
| `UO_PROTOCOL_CLIENT.md` | This documentation |

---

**You now have full control of ClassicUO from Python!** 🎮🔥

The plugin handles all the low-level game communication while you script in Python. Total power! 💪✨
