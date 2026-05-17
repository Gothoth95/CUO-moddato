"""
UO Protocol Client for EffyAssistant
Communicates with ClassicUO via IPC socket to ClassicUO plugin

This module allows Python scripts to directly control the UO client
by communicating with the EffyAssistantBridge C# plugin running in ClassicUO.

Usage:
    from uo_client import UOClient

    client = UOClient()
    client.connect()

    client.say("Hello world!")
    client.attack(0x00001234)
    client.move("north")

    status = client.get_status()
    print(f"HP: {status['hp']}/{status['maxhp']}")
"""

import socket
import time
import logging
from typing import Dict, Optional, Tuple
from enum import Enum

logger = logging.getLogger(__name__)


class Direction(Enum):
    """Movement directions"""
    NORTH = "north"
    NORTHEAST = "northeast"
    EAST = "east"
    SOUTHEAST = "southeast"
    SOUTH = "south"
    SOUTHWEST = "southwest"
    WEST = "west"
    NORTHWEST = "northwest"


class UOClient:
    """
    UO Protocol Client
    Communicates with ClassicUO plugin via TCP socket
    """

    def __init__(self, host: str = "127.0.0.1", port: int = 5555):
        """Initialize UO client

        Args:
            host: Host address (default localhost)
            port: Port number (default 5555)
        """
        self.host = host
        self.port = port
        self.socket = None
        self.connected = False
        self.timeout = 5.0

        logger.info(f"UO Client initialized (host={host}, port={port})")

    def connect(self) -> bool:
        """Connect to ClassicUO plugin

        Returns:
            True if connection successful
        """
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(self.timeout)
            self.socket.connect((self.host, self.port))
            self.connected = True

            # Test connection with ping
            response = self.send_command("ping")
            if response == "pong":
                logger.info("Connected to ClassicUO plugin")
                return True
            else:
                logger.error("Plugin connection test failed")
                self.disconnect()
                return False

        except Exception as e:
            logger.error(f"Connection failed: {e}")
            self.connected = False
            return False

    def disconnect(self):
        """Disconnect from ClassicUO plugin"""
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
        self.connected = False
        logger.info("Disconnected from ClassicUO plugin")

    def send_command(self, command: str) -> str:
        """Send command to plugin and get response

        Args:
            command: Command string (format: "action|param1|param2|...")

        Returns:
            Response from plugin
        """
        if not self.connected:
            logger.error("Not connected to plugin")
            return ""

        try:
            # Send command
            self.socket.sendall(command.encode('utf-8'))

            # Receive response
            response = self.socket.recv(1024).decode('utf-8')
            return response

        except socket.timeout:
            logger.error(f"Command timeout: {command}")
            return ""
        except Exception as e:
            logger.error(f"Command error: {e}")
            self.connected = False
            return ""

    # ===== MESSAGE COMMANDS =====

    def say(self, message: str) -> bool:
        """Say message in game

        Args:
            message: Message text

        Returns:
            True if successful
        """
        logger.info(f"Say: {message}")
        response = self.send_command(f"say|{message}")
        return response == "ok"

    def emote(self, emote: str) -> bool:
        """Perform emote

        Args:
            emote: Emote name (wave, bow, salute, etc.)

        Returns:
            True if successful
        """
        logger.info(f"Emote: {emote}")
        response = self.send_command(f"emote|{emote}")
        return response == "ok"

    def whisper(self, message: str) -> bool:
        """Whisper message

        Args:
            message: Message text

        Returns:
            True if successful
        """
        logger.info(f"Whisper: {message}")
        response = self.send_command(f"whisper|{message}")
        return response == "ok"

    def yell(self, message: str) -> bool:
        """Yell message (broadcast)

        Args:
            message: Message text

        Returns:
            True if successful
        """
        logger.info(f"Yell: {message}")
        response = self.send_command(f"yell|{message}")
        return response == "ok"

    # ===== ACTION COMMANDS =====

    def attack(self, target_serial: int) -> bool:
        """Attack target

        Args:
            target_serial: Serial of target

        Returns:
            True if successful
        """
        logger.info(f"Attack: {target_serial:X8}")
        response = self.send_command(f"attack|{target_serial}")
        return response == "ok"

    def use_object(self, obj_serial: int) -> bool:
        """Use object

        Args:
            obj_serial: Serial of object

        Returns:
            True if successful
        """
        logger.info(f"Use object: {obj_serial:X8}")
        response = self.send_command(f"use_object|{obj_serial}")
        return response == "ok"

    def cast(self, spell_name: str, target_serial: int = 0) -> bool:
        """Cast spell

        Args:
            spell_name: Name of spell
            target_serial: Target serial (0 for self)

        Returns:
            True if successful
        """
        logger.info(f"Cast: {spell_name} on {target_serial:X8}")
        response = self.send_command(f"cast|{spell_name}|{target_serial}")
        return response == "ok"

    def move(self, direction: str) -> bool:
        """Move in direction

        Args:
            direction: Direction name (north, east, south, west, etc.)

        Returns:
            True if successful
        """
        logger.info(f"Move: {direction}")
        response = self.send_command(f"move|{direction}")
        return response == "ok"

    # ===== STATUS COMMANDS =====

    def get_status(self) -> Dict[str, int]:
        """Get player status

        Returns:
            Dictionary with player stats:
            {
                'serial': int,
                'x': int,
                'y': int,
                'z': int,
                'hp': int,
                'maxhp': int,
                'mana': int,
                'maxmana': int
            }
        """
        response = self.send_command("get_status")

        status = {}
        try:
            for item in response.split('|'):
                if ':' in item:
                    key, value = item.split(':')
                    try:
                        status[key] = int(value)
                    except:
                        status[key] = value
        except:
            logger.error(f"Failed to parse status: {response}")

        return status

    def get_hp(self) -> int:
        """Get current HP

        Returns:
            Current HP
        """
        status = self.get_status()
        return status.get('hp', 0)

    def get_max_hp(self) -> int:
        """Get maximum HP

        Returns:
            Maximum HP
        """
        status = self.get_status()
        return status.get('maxhp', 0)

    def get_mana(self) -> int:
        """Get current mana

        Returns:
            Current mana
        """
        status = self.get_status()
        return status.get('mana', 0)

    def get_max_mana(self) -> int:
        """Get maximum mana

        Returns:
            Maximum mana
        """
        status = self.get_status()
        return status.get('maxmana', 0)

    def get_position(self) -> Tuple[int, int, int]:
        """Get player position

        Returns:
            Tuple of (x, y, z) coordinates
        """
        status = self.get_status()
        return (status.get('x', 0), status.get('y', 0), status.get('z', 0))

    def is_alive(self) -> bool:
        """Check if player is alive

        Returns:
            True if HP > 0
        """
        return self.get_hp() > 0

    # ===== ALIAS COMMANDS =====

    def create_alias(self, name: str, serial: int):
        """Create alias for serial

        Args:
            name: Alias name
            serial: Serial number
        """
        logger.info(f"Create alias: {name} = {serial:X8}")
        self.send_command(f"create_alias|{name}|{serial}")

    def get_alias(self, name: str) -> Optional[int]:
        """Get serial from alias

        Args:
            name: Alias name

        Returns:
            Serial number or None
        """
        response = self.send_command(f"get_alias|{name}")
        try:
            return int(response)
        except:
            return None

    # ===== HELPER METHODS =====

    def wait(self, milliseconds: int):
        """Wait/pause

        Args:
            milliseconds: Time to wait in milliseconds
        """
        time.sleep(milliseconds / 1000.0)

    def ensure_connected(self) -> bool:
        """Ensure connection is active, reconnect if needed

        Returns:
            True if connected
        """
        if not self.connected:
            return self.connect()
        return True

    def health_percent(self) -> float:
        """Get health as percentage

        Returns:
            Health percentage (0-100)
        """
        hp = self.get_hp()
        maxhp = self.get_max_hp()
        if maxhp == 0:
            return 0.0
        return (hp / maxhp) * 100.0

    def mana_percent(self) -> float:
        """Get mana as percentage

        Returns:
            Mana percentage (0-100)
        """
        mana = self.get_mana()
        maxmana = self.get_max_mana()
        if maxmana == 0:
            return 0.0
        return (mana / maxmana) * 100.0


# Global client instance
_client_instance = None


def get_client() -> UOClient:
    """Get or create global client instance

    Returns:
        UOClient instance
    """
    global _client_instance
    if _client_instance is None:
        _client_instance = UOClient()
    return _client_instance


def connect() -> bool:
    """Connect global client to ClassicUO

    Returns:
        True if connected
    """
    return get_client().connect()


def disconnect():
    """Disconnect global client"""
    get_client().disconnect()


# Export shortcuts
say = lambda msg: get_client().say(msg)
emote = lambda e: get_client().emote(e)
attack = lambda s: get_client().attack(s)
move = lambda d: get_client().move(d)
cast = lambda s, t=0: get_client().cast(s, t)
get_status = lambda: get_client().get_status()
get_hp = lambda: get_client().get_hp()
get_mana = lambda: get_client().get_mana()
wait = lambda ms: get_client().wait(ms)


if __name__ == "__main__":
    from pathlib import Path

    from effyassistant_runtime_log import install_runtime_logging

    install_runtime_logging(Path(__file__).resolve().parent)

    # Example usage
    print("UO Client Example\n")

    client = UOClient()

    if client.connect():
        print("✓ Connected to ClassicUO plugin\n")

        # Get status
        status = client.get_status()
        print(f"Status: {status}\n")

        # Say hello
        client.say("Ciao a tutti!")
        client.wait(500)

        # Emote
        client.emote("waves")
        client.wait(500)

        # Check health
        hp = client.get_hp()
        print(f"Health: {hp}\n")

        client.disconnect()
        print("✓ Disconnected")
    else:
        print("✗ Failed to connect to ClassicUO plugin")
        print("Make sure ClassicUO is running and the EffyAssistantBridge plugin is active")
