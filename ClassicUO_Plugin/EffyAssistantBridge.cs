using System;
using System.Collections.Generic;
using System.Net;
using System.Net.Sockets;
using System.Text;
using System.Threading;
using System.Threading.Tasks;

// ClassicUO Plugin Bridge
// Allows Python scripts to control UO client via IPC socket

namespace EffyAssistant.ClassicUO
{
    /// <summary>
    /// UO Protocol Bridge - Communicates between ClassicUO and Python
    /// </summary>
    public class EffyAssistantBridge
    {
        private static EffyAssistantBridge _instance;
        private TcpListener _server;
        private bool _running = false;
        private List<TcpClient> _clients = new List<TcpClient>();

        // Game state
        private uint _playerSerial = 0;
        private int _playerX = 0, _playerY = 0, _playerZ = 0;
        private int _playerHP = 0, _playerMaxHP = 100;
        private int _playerMana = 0, _playerMaxMana = 100;
        private Dictionary<uint, string> _aliases = new Dictionary<uint, string>();

        public static EffyAssistantBridge Instance
        {
            get
            {
                if (_instance == null)
                {
                    _instance = new EffyAssistantBridge();
                }
                return _instance;
            }
        }

        /// <summary>
        /// Initialize the bridge
        /// </summary>
        public void Initialize()
        {
            try
            {
                _server = new TcpListener(IPAddress.Loopback, 5555);
                _server.Start();
                _running = true;

                // Start accepting connections in background
                Task.Run(() => AcceptConnections());

                Console.WriteLine("[EffyAssistant] Bridge initialized on port 5555");
            }
            catch (Exception ex)
            {
                Console.WriteLine($"[EffyAssistant] Error: {ex.Message}");
            }
        }

        /// <summary>
        /// Accept incoming connections from Python
        /// </summary>
        private async Task AcceptConnections()
        {
            while (_running)
            {
                try
                {
                    TcpClient client = await _server.AcceptTcpClientAsync();
                    _clients.Add(client);
                    Console.WriteLine("[EffyAssistant] Python client connected");

                    // Handle client in background
                    Task.Run(() => HandleClient(client));
                }
                catch (Exception ex)
                {
                    Console.WriteLine($"[EffyAssistant] Connection error: {ex.Message}");
                }
            }
        }

        /// <summary>
        /// Handle individual client connection
        /// </summary>
        private async Task HandleClient(TcpClient client)
        {
            try
            {
                using (NetworkStream stream = client.GetStream())
                {
                    byte[] buffer = new byte[1024];

                    while (client.Connected && _running)
                    {
                        int bytesRead = await stream.ReadAsync(buffer, 0, buffer.Length);

                        if (bytesRead == 0)
                            break;

                        string command = Encoding.UTF8.GetString(buffer, 0, bytesRead).Trim();
                        string response = ProcessCommand(command);

                        byte[] responseBytes = Encoding.UTF8.GetBytes(response);
                        await stream.WriteAsync(responseBytes, 0, responseBytes.Length);
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine($"[EffyAssistant] Client error: {ex.Message}");
            }
            finally
            {
                client.Close();
                _clients.Remove(client);
            }
        }

        /// <summary>
        /// Process commands from Python
        /// </summary>
        private string ProcessCommand(string command)
        {
            try
            {
                string[] parts = command.Split('|');
                string action = parts[0].ToLower();

                switch (action)
                {
                    case "ping":
                        return "pong";

                    case "get_status":
                        return GetStatus();

                    case "say":
                        if (parts.Length > 1)
                            Say(parts[1]);
                        return "ok";

                    case "emote":
                        if (parts.Length > 1)
                            Emote(parts[1]);
                        return "ok";

                    case "attack":
                        if (parts.Length > 1 && uint.TryParse(parts[1], out uint serial))
                            Attack(serial);
                        return "ok";

                    case "move":
                        if (parts.Length > 2 && Enum.TryParse(parts[1], true, out Direction dir))
                            Move(dir);
                        return "ok";

                    case "use_object":
                        if (parts.Length > 1 && uint.TryParse(parts[1], out uint objSerial))
                            UseObject(objSerial);
                        return "ok";

                    case "cast":
                        if (parts.Length > 2 && uint.TryParse(parts[2], out uint targetSerial))
                            Cast(parts[1], targetSerial);
                        return "ok";

                    case "create_alias":
                        if (parts.Length > 2 && uint.TryParse(parts[2], out uint aliasSerial))
                            _aliases[aliasSerial] = parts[1];
                        return "ok";

                    case "get_alias":
                        if (parts.Length > 1 && _aliases.ContainsKey(uint.Parse(parts[1])))
                            return _aliases[uint.Parse(parts[1])];
                        return "not_found";

                    default:
                        return "unknown_command";
                }
            }
            catch (Exception ex)
            {
                return $"error:{ex.Message}";
            }
        }

        /// <summary>
        /// Get current game status
        /// </summary>
        private string GetStatus()
        {
            return $"player:{_playerSerial}|x:{_playerX}|y:{_playerY}|z:{_playerZ}|hp:{_playerHP}|maxhp:{_playerMaxHP}|mana:{_playerMana}|maxmana:{_playerMaxMana}";
        }

        /// <summary>
        /// Say message in game
        /// </summary>
        public void Say(string message)
        {
            // TODO: Integrate with ClassicUO to send chat packet
            Console.WriteLine($"[EffyAssistant] Say: {message}");
        }

        /// <summary>
        /// Perform emote
        /// </summary>
        public void Emote(string emote)
        {
            // TODO: Send emote packet
            Console.WriteLine($"[EffyAssistant] Emote: {emote}");
        }

        /// <summary>
        /// Attack target
        /// </summary>
        public void Attack(uint targetSerial)
        {
            // TODO: Send attack packet
            Console.WriteLine($"[EffyAssistant] Attack: {targetSerial:X8}");
        }

        /// <summary>
        /// Move in direction
        /// </summary>
        public void Move(Direction direction)
        {
            // TODO: Send movement packet
            Console.WriteLine($"[EffyAssistant] Move: {direction}");
        }

        /// <summary>
        /// Use object
        /// </summary>
        public void UseObject(uint objectSerial)
        {
            // TODO: Send use packet
            Console.WriteLine($"[EffyAssistant] Use: {objectSerial:X8}");
        }

        /// <summary>
        /// Cast spell
        /// </summary>
        public void Cast(string spellName, uint targetSerial)
        {
            // TODO: Send cast packet
            Console.WriteLine($"[EffyAssistant] Cast {spellName} on {targetSerial:X8}");
        }

        /// <summary>
        /// Update player status (called by ClassicUO hooks)
        /// </summary>
        public void UpdatePlayerStatus(uint serial, int x, int y, int z, int hp, int maxhp, int mana, int maxmana)
        {
            _playerSerial = serial;
            _playerX = x;
            _playerY = y;
            _playerZ = z;
            _playerHP = hp;
            _playerMaxHP = maxhp;
            _playerMana = mana;
            _playerMaxMana = maxmana;
        }

        /// <summary>
        /// Shutdown bridge
        /// </summary>
        public void Shutdown()
        {
            _running = false;
            _server?.Stop();
            foreach (var client in _clients)
            {
                client?.Close();
            }
            Console.WriteLine("[EffyAssistant] Bridge shutdown");
        }
    }

    /// <summary>
    /// Movement directions
    /// </summary>
    public enum Direction
    {
        North = 0,
        NorthEast = 1,
        East = 2,
        SouthEast = 3,
        South = 4,
        SouthWest = 5,
        West = 6,
        NorthWest = 7
    }
}
