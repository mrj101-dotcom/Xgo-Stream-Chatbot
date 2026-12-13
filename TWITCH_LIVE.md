# Twitch Live — Xgo Stream Chatbot

**Price: US$49 one-off — part of the Xgo Stream Chatbot pack**
**By Joel Garland — Xgo AI**

How to take this bot from the demo to **real, live Twitch chat**,
step by step. Nothing here connects to Twitch until **you**
run it live with **your own** account and token.

> **Safety first:** never share your OAuth token. Never put it in
> chat, in a screenshot, in code, or in an email. If it leaks,
> get a new one at once and throw the old one away. A leaked
> token lets someone chat as your bot.
>
> Do **not** send Joel or anyone your token in chat. The token
> goes only in your own terminal, as an environment variable.

## What you need before you start

- A computer that stays on while you stream (the bot runs in
  a terminal window — close the terminal and the bot leaves).
- Python 3 installed (`python3 --version` to check).
- This folder, unzipped, with `chatbot.py` and `twitch_setup.py`
  in it.
- Your own Twitch account (your streaming channel).
- A **separate** Twitch account for the bot.
- About 15 minutes, and a human moderator watching for the
  first test.

## Step 1 — Use your Twitch account

Use the Twitch account you already stream from. That is the
channel the bot will join — your channel name, in lower case,
with no `#`.

Write it down on the checklist (`TWITCH_LIVE_CHECKLIST.md`):
your channel name is the value for `TWITCH_CHANNEL`.

## Step 2 — Create a bot account

1. Go to https://www.twitch.tv/ and sign up for a **separate**
   account for the bot — for example `GarlandBot`.
   Do not use your main streaming account as the bot.
2. Log in to that bot account once, so Twitch knows it is real.
3. Keep the bot account's login safe, the same as any account.

## Step 3 — Make the bot a moderator in your channel

In your own channel chat, type:

```
/mod GarlandBot
```

Use your bot's actual username, not `GarlandBot`, unless that
is what you chose. Being a moderator lets the bot chat without
being caught by slow mode, and lets people see it is trusted.

## Step 4 — Get an OAuth token (as the bot account)

The bot logs in to Twitch chat with an OAuth token, not a
password. Get one here:

1. Log in at https://twitchapps.com/tmi/ **as the bot account**
   (not your main account).
2. Click **Connect** / **Authorize**. Twitch will show a token
   that starts with `oauth:` — for example `oauth:abc123...`.
3. Copy that token somewhere safe, for example a password
   manager. **Do not post it anywhere, and do not put it in
   code.**
4. If the token ever leaks, go back to the same page, get a new
   token, and throw the old one away.

Developers: the same token can also be made in the
[Twitch developer console](https://dev.twitch.tv/console) with
the `chat:read` and `chat:edit` scopes. The tmi page above is
the quickest way for most streamers.

## Step 5 — Set the environment variables

In the **same terminal** you will run the bot from, set three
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

## Step 6 — Dry-run first (no connection)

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

If it lists setup problems, fix those first (see "If it does
not reply" below). If it looks right, go live.

## Step 7 — Run it live

```bash
python3 twitch_setup.py
```

To run without welcoming new chatters when they join:

```bash
python3 twitch_setup.py --no-welcome
```

The bot joins your channel and listens. **Keep that terminal
open while you stream — if you close it, the bot leaves.**

## Step 8 — Test `!hello` in your own channel

1. Go live, or open your own channel chat.
2. In chat, type `!hello` — the bot should answer right away.
3. Try `!song`, `!socials`, `!commands`, and a normal message
   like `hi` or `lets go`.
4. Try a community command: `!shoutout CoolumCoastWalks`
   — the bot should reply with a link to that streamer's
   Twitch channel: `https://twitch.tv/CoolumCoastWalks`
5. Try `!raid ByronBayBen` — same idea, with a raid link.
6. Try a kind message, like `feeling really sad today` —
   the bot gives a warm, canned, supportive reply (see
   `PERSONALITY.md`). It is not a counsellor and never gives
   medical advice.
7. Watch the terminal: flagged messages (banned words, caps
   spam, link spam) are logged there only. **The bot never
   times anyone out or bans anyone** — you or a human moderator
   decide what to do with flagged messages.

## Step 9 — If it does not reply

| Problem | What to do |
|---|---|
| `TWITCH_OAUTH_TOKEN is not set.` | Set the three variables in step 5, in the same terminal, then try again. |
| `must start with 'oauth:'` | Copy the full token from twitchapps.com/tmi/ — it starts with `oauth:`. |
| `could not connect to irc.chat.twitch.tv` | Check your internet connection and firewall. Twitch IRC is on port 6667. |
| Bot joins but never replies | Check the terminal for errors, check the bot is a moderator (`/mod`), and check Twitch slow mode / follower-only mode is not blocking it. |
| `Login authentication failed` in the terminal | The token is wrong or expired, or it belongs to a different account. Get a fresh token as the **bot** account (step 4). |
| Token leaked | Get a new token at once and delete the old one. Never share a token. |
| Bot replies in the wrong channel | Check `TWITCH_CHANNEL` — it must be your channel name, in lower case, with no `#`. |

If it still does not work, stop the bot (step 10), run the
dry-run again (step 6), and check each line against the
checklist. Do not post your token anywhere while asking for help.

## Step 10 — How to stop it

- In the terminal running the bot, press **Ctrl+C**. The bot
  leaves the channel.
- Or close the terminal window. The bot leaves.
- To go live again later, set the three environment variables
  again (step 5) and run `python3 twitch_setup.py`.

## What the bot does live

- Answers the 20 commands in `COMMANDS.md` (`!hello`,
  `!song`, `!uptime`, `!socials`, `!rules`, `!shoutout`,
  `!raid`, `!clip`, `!stats`, `!topchatters`, and more).
- Replies to normal chat, not just commands — greetings,
  questions, hype, thank-yous.
- Gives warm, canned, empathetic replies when someone sounds
  sad, stressed, frustrated, happy, or in distress — and says
  plainly it is only a bot, suggesting a trusted person or a
  professional support service if someone is in distress.
  It never gives medical advice.
- Welcomes new chatters once per session (unless you run it
  with `--no-welcome`).
- Flags banned words, caps spam, and link spam in the terminal
  log only — it takes **no action** on its own.
- `!clip` saves a demo clip note locally (`clips.txt`); it does
  **not** make a real Twitch clip. A real connected bot would
  call Twitch's clip API instead.

## Honest limits

- Live Twitch needs **your own** account, bot account, and
  OAuth token. None are included in this pack.
- The bot connects to Twitch IRC only. It does not connect to
  YouTube or Kick — see `README.md` for those platforms.
- No guarantee of uptime, moderation, or any result. Twitch
  can change its chat rules or API at any time.
- Follow Twitch's rules about bots, spam, rate limits, and
  moderation. A bot that breaks them can get the account
  suspended — see https://help.twitch.tv/ and the Twitch
  Terms of Service.
- Keep a human moderator in charge. Automated moderation
  makes mistakes — review flagged messages by hand before
  acting.
- Demo / educational starter only. Test in your own channel
  first, with a human moderator watching.

## Files in this pack

- `TWITCH_LIVE.md` — this guide (real Twitch live, step by step).
- `TWITCH_LIVE_CHECKLIST.md` — tick-off checklist for going live.
- `TWITCH_SETUP.md` — the full technical setup reference.
- `twitch_setup.py` — the Twitch IRC connector (dry-run + live).
- `chatbot.py` — the reply logic (commands, auto-replies, empathy).
- `COMMANDS.md` — all 20 commands. `PERSONALITY.md` — the bot's
  persona and empathy limits. `STREAMERS.md` — demo streamer
  friends and how to add your own.
