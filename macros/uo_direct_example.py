"""
UO Direct Control Example
Uses UO Protocol Client to directly control ClassicUO

This macro demonstrates real control of the game character
using the EffyAssistantBridge plugin in ClassicUO.

Requirements:
- ClassicUO running
- EffyAssistantBridge plugin installed and active
- UO server connection active
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from uo_client import UOClient
import time


def example_1_greeting():
    """Example 1: Simple greeting"""
    print("\n=== Example 1: Greeting ===\n")

    client = UOClient()
    if not client.connect():
        print("✗ Failed to connect to ClassicUO plugin")
        return False

    # Say hello
    client.say("Ciao a tutti!")
    time.sleep(500 / 1000.0)

    # Emote
    client.emote("waves hello")
    time.sleep(500 / 1000.0)

    # Whisper
    client.whisper("Come state voi?")

    client.disconnect()
    print("✓ Greeting complete")
    return True


def example_2_health_check():
    """Example 2: Check health and heal"""
    print("\n=== Example 2: Health Check ===\n")

    client = UOClient()
    if not client.connect():
        print("✗ Failed to connect")
        return False

    # Get current health
    hp = client.get_hp()
    max_hp = client.get_max_hp()
    health_pct = client.health_percent()

    print(f"Current Health: {hp}/{max_hp} ({health_pct:.1f}%)")

    if health_pct < 50:
        print("Health is low! Should use healing potion...")
        client.say("Healing myself...")
        # Would use_object(potion_serial) here
    else:
        print("Health is good!")

    client.disconnect()
    return True


def example_3_movement():
    """Example 3: Movement"""
    print("\n=== Example 3: Movement ===\n")

    client = UOClient()
    if not client.connect():
        print("✗ Failed to connect")
        return False

    # Get current position
    x, y, z = client.get_position()
    print(f"Current Position: ({x}, {y}, {z})")

    # Move in different directions
    directions = ["north", "east", "south", "west"]

    for direction in directions:
        print(f"Moving {direction}...")
        client.move(direction)
        time.sleep(1000 / 1000.0)  # Wait 1 second

    # Get new position
    x, y, z = client.get_position()
    print(f"New Position: ({x}, {y}, {z})")

    client.disconnect()
    return True


def example_4_combat():
    """Example 4: Combat scenario"""
    print("\n=== Example 4: Combat ===\n")

    client = UOClient()
    if not client.connect():
        print("✗ Failed to connect")
        return False

    # Enemy serial (you would get this from game)
    enemy_serial = 0x00001234

    # Attack
    print(f"Attacking enemy {enemy_serial:X8}...")
    client.attack(enemy_serial)
    time.sleep(500 / 1000.0)

    # Check health during combat
    while client.is_alive():
        hp = client.get_hp()
        print(f"Current HP: {hp}")

        # If health is low, stop
        if client.health_percent() < 30:
            print("Health too low! Retreating...")
            client.move("north")
            break

        time.sleep(2000 / 1000.0)

    client.disconnect()
    return True


def example_5_spellcasting():
    """Example 5: Spell casting"""
    print("\n=== Example 5: Spellcasting ===\n")

    client = UOClient()
    if not client.connect():
        print("✗ Failed to connect")
        return False

    # Check mana
    mana = client.get_mana()
    max_mana = client.get_max_mana()

    print(f"Mana: {mana}/{max_mana}")

    if mana >= 20:
        # Cast heal spell on self
        print("Casting Heal...")
        client.cast("Heal", 0)  # 0 = self
        time.sleep(3000 / 1000.0)

        # Check new mana
        new_mana = client.get_mana()
        print(f"Mana after cast: {new_mana}")
    else:
        print("Not enough mana to cast")

    client.disconnect()
    return True


def example_6_alias_system():
    """Example 6: Using aliases"""
    print("\n=== Example 6: Alias System ===\n")

    client = UOClient()
    if not client.connect():
        print("✗ Failed to connect")
        return False

    # Create aliases for common targets
    client.create_alias("enemy", 0x00001234)
    client.create_alias("healer", 0x00005678)
    client.create_alias("mypet", 0x000090AB)

    print("Aliases created:")
    print("  enemy: 0x00001234")
    print("  healer: 0x00005678")
    print("  mypet: 0x000090AB")

    # Use alias
    enemy = client.get_alias("enemy")
    if enemy:
        print(f"\nAttacking alias 'enemy': {enemy:X8}")
        client.attack(enemy)

    client.disconnect()
    return True


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("UO DIRECT CONTROL EXAMPLES")
    print("="*60)

    print("\nThese examples demonstrate real control of ClassicUO")
    print("using the UO Protocol Client via IPC socket.")
    print("\nRequirements:")
    print("  • ClassicUO running")
    print("  • EffyAssistantBridge plugin active")
    print("  • Connected to UO server")

    # Uncomment to run examples:

    # example_1_greeting()
    # example_2_health_check()
    # example_3_movement()
    # example_4_combat()
    # example_5_spellcasting()
    # example_6_alias_system()

    # For now, just test connection
    print("\n" + "="*60)
    print("Testing Connection...")
    print("="*60 + "\n")

    client = UOClient()
    if client.connect():
        print("✓ Connected to ClassicUO plugin!")
        print("\nYou can now use uo_client to control the game.")
        print("\nExample:")
        print("  from uo_client import UOClient")
        print("  client = UOClient()")
        print("  client.connect()")
        print("  client.say('Hello world!')")
        print("  client.get_status()")
        client.disconnect()
    else:
        print("✗ Failed to connect to ClassicUO plugin")
        print("\nMake sure:")
        print("  1. ClassicUO is running")
        print("  2. EffyAssistantBridge plugin is installed")
        print("  3. Plugin is active (check ClassicUO console)")
        print("  4. You're connected to UO server")

    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
