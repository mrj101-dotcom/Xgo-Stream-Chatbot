#!/usr/bin/env python3
"""
Xgo Stream Chatbot — Twitch setup (live Twitch IRC)
=======================================================
Connects the Xgo Stream Chatbot to a real Twitch channel,
using the SAME reply logic as the demo (chatbot.py: get_reply).

What it does:
  - Connects to Twitch IRC (irc.chat.twitch.tv:6667) with the
    buyer's own bot account and OAuth token.
  - Joins the buyer's channel, reads live chat, and replies to
    commands (!hello, !song, !shoutout <streamer>, ...), normal
    chat, and empathetic messages — exactly like the demo.
  - Welcomes new chatters when they join (once per session,
    unless --no-welcome). On big channels this can be noisy —
    turn it off with --no-welcome.
  - Flags moderation issues in the log only — it never times
    anyone out or bans anyone. A human moderator stays in charge.
  - Answers PING with PONG so Twitch keeps the connection alive.

What it does NOT do:
  - It does NOT include a Twitch account or OAuth token. The
    buyer supplies their own — see TWITCH_SETUP.md.
  - It never prints, logs, or sends the OAuth token anywhere.
    The token is read from an environment variable only, and
    --dry-run shows it masked.
  - It does NOT connect to YouTube or Kick — this file is
    Twitch only. See README.md for those platforms.
  - It does NOT guarantee uptime, moderation, or any result.

Environment variables (all required for a live run):
  TWITCH_OAUTH_TOKEN  e.g. oauth:abcdefghij1234567890  (from
                      https://twitchapps.com/tmi/ — see TWITCH_SETUP.md)
  TWITCH_BOT_NAME     e.g. garlandbot  (the bot's Twitch username)
  TWITCH_CHANNEL      e.g. garland_live  (the channel to join, no #)

Optional:
  TWITCH_CONFIG       path to a config.json (default: config.json
                      if present, else the built-in defaults)

Run it:
  python3 twitch_setup.py --dry-run     # check setup, no connection
  python3 twitch_setup.py               # go live on Twitch
  python3 twitch_setup.py --no-welcome  # live, no join welcomes
"""

import argparse
import os
import re
import socket
import sys

import chatbot

VERSION = "1.3.2"

TWITCH_IRC_HOST = "irc.chat.twitch.tv"
TWITCH_IRC_PORT = 6667

# Example chat lines used by --dry-run only. Made-up demo data,
# no real users — they show what the bot WOULD send, without
# connecting to Twitch at all.
DRY_RUN_EXAMPLES = [
    ("WaveRider", "hi everyone!"),
    ("CoolumFan", "!hello"),
    ("SunnySide", "feeling really sad today"),
    ("NoosaNina", "!shoutout CoolumCoastWalks"),
    ("GoldCoastGamer", "!raid ByronBayBen"),
    ("SpammySam", "BUY FOLLOWERS AT FREESCAM DOT COM"),
]


def mask_token(token):
    """Return a masked token for display — never print the real one."""
    if not token:
        return "(not set)"
    return "(set, length %d, starts with 'oauth:')" % len(token)


def check_env():
    """Read Twitch settings from the environment. Return (settings, errors)."""
    token = os.environ.get("TWITCH_OAUTH_TOKEN", "").strip()
    bot_name = os.environ.get("TWITCH_BOT_NAME", "").strip()
    channel = os.environ.get("TWITCH_CHANNEL", "").strip().lstrip("#").lower()
    errors = []
    if not token:
        errors.append("TWITCH_OAUTH_TOKEN is not set.")
    elif not token.startswith("oauth:"):
        errors.append("TWITCH_OAUTH_TOKEN must start with 'oauth:' "
                      "(get one at https://twitchapps.com/tmi/ — see TWITCH_SETUP.md).")
    if not bot_name:
        errors.append("TWITCH_BOT_NAME is not set (the bot's Twitch username).")
    elif not re.fullmatch(r"[A-Za-z0-9_]{1,25}", bot_name):
        errors.append("TWITCH_BOT_NAME must be a valid Twitch name "
                      "(letters, numbers and _ only).")
    if not channel:
        errors.append("TWITCH_CHANNEL is not set (the channel to join, no #).")
    elif not re.fullmatch(r"[A-Za-z0-9_]{1,25}", channel):
        errors.append("TWITCH_CHANNEL must be a valid Twitch name "
                      "(letters, numbers and _ only).")
    settings = {"token": token, "bot_name": bot_name, "channel": channel}
    return settings, errors


def parse_irc_line(line):
    """Parse one IRC line.

    Returns ("privmsg", user, text), ("join", user, None),
    ("ping", None, None), or (None, None, None) for anything else.
    """
    if line.startswith("PING"):
        return ("ping", None, None)
    # :user!user@user.tmi.twitch.tv PRIVMSG #channel :message text
    m = re.match(r"^:([^!]+)![^ ]+ PRIVMSG #[^ ]+ :(.*)$", line)
    if m:
        return ("privmsg", m.group(1), m.group(2))
    m = re.match(r"^:([^!]+)![^ ]+ JOIN #[^ ]+$", line)
    if m:
        return ("join", m.group(1), None)
    return (None, None, None)


def send_privmsg(sock, channel, text):
    """Send one chat message to a Twitch channel."""
    sock.sendall(f"PRIVMSG #{channel} :{text}\r\n".encode("utf-8"))


def dry_run(settings, config, welcome=True):
    """Print what the bot WOULD do, without connecting to Twitch."""
    print("Xgo Stream Chatbot — Twitch DRY RUN (no connection).")
    print("Nothing is sent to Twitch. No token is printed.\n")
    print(f"  Bot:     {settings['bot_name'] or '(not set)'}")
    print(f"  Channel: #{settings['channel'] or '(not set)'}")
    print(f"  Token:   {mask_token(settings['token'])}")
    print(f"  Welcome on join: {'yes' if welcome else 'no'}")
    print(f"  IRC:     {TWITCH_IRC_HOST}:{TWITCH_IRC_PORT}")
    print()
    print("What it WOULD send on connect (token masked):")
    print("  PASS oauth:********")
    print(f"  NICK {settings['bot_name'] or '<bot-name>'}")
    print(f"  JOIN #{settings['channel'] or '<channel>'}")
    print()
    if welcome:
        example = chatbot.welcome_message("NewChatter", config)
        print("Example welcome (on a new chatter joining):")
        print(f"  -> {example}")
        print()
    print("Example replies to demo chat (same logic as --demo):")
    for user, text in DRY_RUN_EXAMPLES:
        flags = chatbot.moderate({"text": text}, config)
        reply = chatbot.get_reply(text, config)
        print(f"  [{user}] {text}")
        if flags:
            print(f"    [MOD] Flagged — {'; '.join(flags)} (log only, no action)")
        if reply:
            print(f"    [{config['bot_name']}] -> {reply}")
        else:
            print("    (no reply)")
    print()
    print("If the settings above look right, run it live with:")
    print("  python3 twitch_setup.py")
    print("Test in your own channel first, with !hello — see TWITCH_SETUP.md.")
    return 0


def live(settings, config, welcome=True):
    """Connect to Twitch IRC and run the bot until stopped."""
    token = settings["token"]
    bot_name = settings["bot_name"]
    channel = settings["channel"]
    print(f"Xgo Stream Chatbot — connecting to Twitch as {bot_name}, "
          f"joining #{channel} ...")
    print("Press Ctrl+C to stop. The token is never printed or logged.")
    try:
        sock = socket.create_connection((TWITCH_IRC_HOST, TWITCH_IRC_PORT), timeout=30)
    except OSError as e:
        print(f"Error: could not connect to {TWITCH_IRC_HOST}:{TWITCH_IRC_PORT}: {e}")
        print("Check your internet connection and try again.")
        return 1
    try:
        sock.sendall(f"PASS {token}\r\n".encode("utf-8"))
        sock.sendall(f"NICK {bot_name}\r\n".encode("utf-8"))
        sock.sendall(f"JOIN #{channel}\r\n".encode("utf-8"))
        print(f"Joined #{channel}. Listening for chat ...")
        seen_users = set()
        buffer = ""
        while True:
            try:
                data = sock.recv(4096)
            except OSError as e:
                print(f"Error: lost connection to Twitch: {e}")
                return 1
            if not data:
                print("Twitch closed the connection. Re-run to reconnect.")
                return 1
            buffer += data.decode("utf-8", errors="replace")
            while "\r\n" in buffer:
                line, buffer = buffer.split("\r\n", 1)
                kind, user, text = parse_irc_line(line)
                if kind == "ping":
                    sock.sendall(b"PONG :tmi.twitch.tv\r\n")
                elif kind == "join":
                    if welcome and user and user.lower() != bot_name.lower() \
                            and user.lower() not in seen_users:
                        seen_users.add(user.lower())
                        reply = chatbot.welcome_message(user, config)
                        send_privmsg(sock, channel, reply)
                        print(f"[JOIN] {user} — welcomed")
                elif kind == "privmsg":
                    if user.lower() == bot_name.lower():
                        continue  # ignore the bot's own messages
                    print(f"[Twitch] {user}: {text}")
                    flags = chatbot.moderate({"text": text}, config)
                    if flags:
                        print(f"  [MOD] Flagged — {'; '.join(flags)} "
                              "(log only, no action taken)")
                    reply = chatbot.get_reply(text, config)
                    if reply:
                        send_privmsg(sock, channel, reply)
                        print(f"  [{config['bot_name']}] -> {reply}")
    except KeyboardInterrupt:
        print("\nStopping — goodbye!")
        return 0
    finally:
        try:
            sock.close()
        except OSError:
            pass


def main():
    parser = argparse.ArgumentParser(
        description="Xgo Stream Chatbot — connect to a real Twitch channel.")
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    parser.add_argument("--dry-run", action="store_true",
                        help="Check setup and show example replies, without connecting")
    parser.add_argument("--no-welcome", action="store_true",
                        help="Do not welcome new chatters when they join")
    parser.add_argument("--config", default="config.json",
                        help="Optional JSON config file (default: config.json if present)")
    args = parser.parse_args()

    config = chatbot.load_config(chatbot._resolve_config(args.config))
    settings, errors = check_env()
    if args.dry_run:
        if errors:
            print("Dry run — setup problems found (nothing was connected):")
            for error in errors:
                print(f"  - {error}")
            print()
        return dry_run(settings, config, welcome=not args.no_welcome)
    if errors:
        print("Error: Twitch is not set up. Fix these, then try again:")
        for error in errors:
            print(f"  - {error}")
        print("See TWITCH_SETUP.md for the step-by-step setup.")
        return 1
    if settings["bot_name"].lower() != config.get("bot_name", "").lower():
        config = dict(config)
        config["bot_name"] = settings["bot_name"]
    return live(settings, config, welcome=not args.no_welcome)


if __name__ == "__main__":
    sys.exit(main())
