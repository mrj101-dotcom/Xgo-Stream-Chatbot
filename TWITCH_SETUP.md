# Twitch Setup — Garland Stream Chatbot

**Price: US$49 one-off — part of the Garland Stream Chatbot pack**

How to set the bot up on your own Twitch channel, step by step.
No Twitch account or token is included — you supply your own.

## Before you start

- You need a Twitch account for yourself, and a computer (or a
  small server) that stays online while you stream.
- The bot runs in the terminal. It replies instantly in the demo;
  live speed depends on Twitch and your internet connection.
- **Never share your OAuth token.** Never put it in code, in a
  screenshot, or in a chat message. If it leaks, rotate it at
  once (get a new one and delete the old one — see step 2).

## Step 1 — Create a Twitch account for the bot

1. Go to https://www.twitch.tv/ and sign up for a **separate**
   account for the bot — for example `GarlandBot`. Do not use
   your main streaming account as the bot.
2. Log in to that bot account once, so Twitch knows it is real.
3. Make the bot a **moderator** in your channel, so it can chat
   without being caught by slow mode. In your channel chat, type:
   ```
   /mod GarlandBot
   ```
   (Use your bot's actual username, not `GarlandBot`, unless
   that is what you chose.)

## Step 2 — Get an OAuth token

The bot logs in to Twitch chat with an OAuth token, not a
password. Get one here:

1. Log in at https://twitchapps.com/tmi/ **as the bot account**
   (not your main account).
2. Click **Connect** / **Authorize**. Twitch will show a token
   that starts with `oauth:` — for example `oauth:abc123...`.
3. Copy that token somewhere safe, for example a password
   manager. **Do not post it anywhere, and do not put it in code.**
4. If the token ever leaks, go back to the same page, get a new
   token, and throw the old one away. A leaked token lets
   someone chat as your bot.

(Developers: the same token can also be made in the
[Twitch developer console](https://dev.twitch.tv/console) with
the `chat:read` and `chat:edit` scopes. The tmi page above is
the quickest way for most streamers.)

## Step 3 — Set the environment variables

In the same terminal you will run the bot from, set three
variables. Replace the values with your own:

**Mac / Linux:**
```bash
export TWITCH_OAUTH_TOKEN='oauth:YOUR_TOKEN_HERE'
export TWITCH_BOT_NAME='GarlandBot'
export TWITCH_CHANNEL='garland_live'
```

**Windows (PowerShell):**
```powershell
$env:TWITCH_OAUTH_TOKEN='oauth:YOUR_TOKEN_HERE'
$env:TWITCH_BOT_NAME='GarlandBot'
$env:TWITCH_CHANNEL='garland_live'
```

Notes:

- `TWITCH_CHANNEL` is the channel to join, without a `#` —
  usually your own channel name, in lower case.
- The token is read from the environment only. It is never
  printed, logged, or written to a file by this bot.
- Close the terminal and the variables go away — set them again
  next time, or use your operating system's own secrets store.

## Step 4 — Dry-run first (no connection)

Check the setup without connecting to Twitch at all:

```bash
python3 twitch_setup.py --dry-run
```

It prints the bot name, channel, and whether a token is set
(the token itself is masked — only its length is shown), the
IRC commands it *would* send, a welcome message, and example
replies to demo chat — including an example `!shoutout`:

```
[NoosaNina] !shoutout CoolumCoastWalks
  [GarlandBot] -> Shoutout to CoolumCoastWalks! Go show them some love: https://twitch.tv/CoolumCoastWalks
```

If it lists setup problems, fix those first (see "Trouble?"
below). If it looks right, go live.

## Step 5 — Run it live

```bash
python3 twitch_setup.py
```

To run without welcoming new chatters when they join:

```bash
python3 twitch_setup.py --no-welcome
```

The bot joins your channel and listens. Keep that terminal
open while you stream — if you close it, the bot leaves.

## Step 6 — Test in your own channel

1. Go live, or open your own channel chat.
2. In chat, type `!hello` — the bot should answer right away.
3. Try `!song`, `!socials`, `!commands`, and a normal message
   like `hi` or `lets go`.
4. Try a community command: `!shoutout CoolumCoastWalks`
   — the bot should reply with a link to that streamer's
   Twitch channel: `https://twitch.tv/CoolumCoastWalks`
5. Try `!raid ByronBayBen` — same idea, with a raid link.
6. Watch the terminal: flagged messages (banned words, caps
   spam, link spam) are logged there only. **The bot never
   times anyone out or bans anyone** — you or a human moderator
   decide what to do with flagged messages.

## Step 7 — Moderation and rules

- The bot **flags only**. It does not time out, ban, or delete
  messages. Keep a human moderator in charge, and review
  flagged messages by hand before acting.
- Edit the banned words, rules, song, and socials in
  `config.example.json` (copy it to `config.json` first).
  See `COMMANDS.md` for all 20 commands, and `STREAMERS.md`
  for the demo streamer-friends list and how to add your own.
- Follow Twitch's rules about bots, spam, rate limits, and
  moderation. A bot that breaks them can get the account
  suspended — see
  https://help.twitch.tv/ and the Twitch Terms of Service.
- Do not use the bot to spam other channels, advertise without
  permission, or harass anyone. `!shoutout` and `!raid` are
  for streamers you know and who are happy to be shouted out.

## Trouble?

| Problem | What to do |
|---|---|
| `TWITCH_OAUTH_TOKEN is not set.` | Set the three variables in step 3, in the same terminal, then try again. |
| `must start with 'oauth:'` | Copy the full token from twitchapps.com/tmi/ — it starts with `oauth:`. |
| `could not connect to irc.chat.twitch.tv` | Check your internet connection and firewall. Twitch IRC is on port 6667. |
| Bot joins but never replies | Check the terminal for errors, check the bot is a moderator (`/mod`), and check Twitch slow mode / follower-only mode is not blocking it. |
| `Login authentication failed` in the terminal | The token is wrong or expired, or it belongs to a different account. Get a fresh token as the **bot** account (step 2). |
| Token leaked | Get a new token at once and delete the old one. Never share a token. |

## Honest limits

- Live Twitch needs **your own** account, bot account, and
  OAuth token. None are included in this pack.
- The bot connects to Twitch IRC only. It does not connect to
  YouTube or Kick — see README.md for those platforms.
- No guarantee of uptime, moderation, or any result. Twitch
  can change its chat rules or API at any time.
- Demo / educational starter only. Test in your own channel
  first, with a human moderator watching.
