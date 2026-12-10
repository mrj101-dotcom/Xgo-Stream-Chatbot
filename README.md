# Garland Stream Chatbot — YouTube / Twitch / Kick

**Price: US$49 one-off — By Joel Garland — Garland AI**

A simple stream-chat bot starter for YouTube, Twitch and Kick.
Demo only — no real streaming account is needed to try it.

## What it does

- Reads sample chat messages from `sample_chat.json` (28 made-up
  messages across YouTube, Twitch and Kick).
- Answers chat commands — see `COMMANDS.md` for all 20:
  `!hello`, `!song`, `!uptime`, `!socials`, `!rules`, and more.
- Also replies to normal chat, not just `!commands` — greetings,
  questions, hype, and thank-yous.
- Empathy layer — see `PERSONALITY.md`: it picks up on
  sad, stressed, frustrated, happy, or distressed-sounding demo
  messages and gives a warm, canned, supportive reply. It is
  **not a real mind, not real feelings, and not a counsellor**.
  It never gives medical advice, and if someone sounds in
  distress it says plainly it is only a demo bot and suggests
  talking to a trusted person or a professional support service.
- Moderates demo messages: flags banned words, caps spam, and
  link spam, and prints a moderation log. It flags only — it
  takes no action.
- Community: `!shoutout <streamer>` and `!raid <streamer>`
  send a link to another streamer's Twitch channel, and new
  chatters get a welcome message on live Twitch (see
  `COMMANDS.md` and `STREAMERS.md`).
- **Twitch setup is included** — see `TWITCH_SETUP.md` and
  `twitch_setup.py`. With your own Twitch bot account and
  OAuth token (from environment variables, never in code),
  the bot can join your real Twitch channel and answer live
  chat with the same replies as the demo. Test it first with
  `python3 twitch_setup.py --dry-run` — that connects to
  nothing and shows what it *would* send.
- Writes a moderation log to a file with `--output` if you ask it to.

## What it does NOT do

- It is **not connected** to YouTube, Twitch, or Kick.
  (`chatbot.py` on its own never connects to anything. The
  Twitch live path is in `twitch_setup.py` — see
  "Set it up on Twitch" above — and it only connects when
  *you* run it with *your own* token.)
- It does **not** read a real live chat, send real messages, time
  anyone out, or ban anyone on a real platform — except through
  `twitch_setup.py`, run by you, with your own account.
- It does **not** use a real API key, OAuth token, or account.
- It does **not** guarantee moderation, uptime, or any result.
  A human moderator must always review flagged messages.

## Set it up on Twitch

Full step-by-step guide: **`TWITCH_SETUP.md`**.

Short version:

1. Create a separate Twitch account for the bot, and make it
   a moderator in your channel (`/mod GarlandBot`).
2. Get an OAuth token as the bot account from
   https://twitchapps.com/tmi/ — it starts with `oauth:`.
   **Never share it, never put it in code.**
3. Set three environment variables in your terminal:
   ```
   export TWITCH_OAUTH_TOKEN='oauth:YOUR_TOKEN_HERE'
   export TWITCH_BOT_NAME='GarlandBot'
   export TWITCH_CHANNEL='garland_live'
   ```
4. Dry-run first — connects to nothing:
   ```
   python3 twitch_setup.py --dry-run
   ```
   It shows the setup, a welcome message, and example replies
   including `!shoutout CoolumCoastWalks`.
5. Go live:
   ```
   python3 twitch_setup.py
   ```
6. Test in your own channel with `!hello`, then
   `!shoutout CoolumCoastWalks` and `!raid ByronBayBen`.
7. The bot flags moderation issues in the terminal log only —
   it never times anyone out or bans anyone. A human moderator
   stays in charge, and Twitch's rules apply.

Honest limits: live Twitch needs **your own** account, bot
account, and OAuth token — none are included. The bot connects
to Twitch IRC only. No guarantee of uptime or results, and
Twitch can change its chat rules at any time.

## Try it — 6 steps

1. Open a terminal in this folder.
2. Check Python is installed: `python3 --version`
3. Run the demo:
   ```
   python3 chatbot.py --demo
   ```
4. Try your own chat file:
   ```
   python3 chatbot.py --file sample_chat.json --output moderation-log.txt
   ```
5. Try interactive mode — type chat messages and get replies:
   ```
   python3 chatbot.py --interactive
   ```
   Try: `hi`, `how are you today?`, `when do you stream?`,
   `lets gooo`, `thanks!`, `feeling really sad today`,
   `so stressed and overwhelmed`, `!song`, then `/quit`.
6. Edit `config.example.json` (copy it to `config.json` first) to
   change the bot name, banned words, song, socials, and rules.
   Edit the persona and empathy replies in `PERSONALITY.md` and
   in `chatbot.py` (`empathy_reply` / `auto_reply`).

## Try it — example output

```
Garland Stream Chatbot — SIMULATED demo data only.
[Twitch] WaveRider: !hello
  [GarlandBot] Hello! Welcome to the stream — I'm GarlandBot, the demo bot.
[Twitch] SpammySam: BUY FOLLOWERS AT FREESCAM DOT COM ...
  [MOD] Flagged — banned word: 'freescam'; caps spam (100% caps) (demo only, no action taken)
Processed 28 messages.
Bot replies: 14  |  Auto-replies to normal chat: 11  |  Flagged for moderation: 3
```

### Auto-replies to normal chat (not just `!commands`)

| Chatter says… | Bot replies… |
|---|---|
| `hi` / `hello` / `hey` / `good morning` | A warm greeting, and points to `!commands`. |
| `how are you?` | "Doing great, thanks for asking! … how about you?" |
| `what game is this?` / `what are you playing?` | Today's stream title. |
| `when do you stream?` | Demo schedule — check the channel page for real times. |
| `what are the rules?` | The chat rules. |
| `lets go` / `gg` / `wow` / `great stream` | "Let's gooo! Thanks for the hype!" |
| `thanks` / `thank you` | "You're welcome — thanks for being here!" |

### Empathy replies (see `PERSONALITY.md`)

| Chatter sounds… | Bot replies… |
|---|---|
| Sad / down / lonely / bad day | "That sounds tough — I'm sorry you're having a hard day. Take your time, there's no rush here. We're glad you're here with us." |
| Stressed / anxious / overwhelmed | "That sounds like a lot to carry right now. Take a slow breath with us — you've got this, one step at a time." |
| Frustrated / angry | "I hear you — that sounds really frustrating. It's okay to feel that way. Take a moment, we're with you." |
| Happy / excited / great news | "That's wonderful — so glad to hear it! Thanks for sharing the good news with us, we're celebrating with you." |
| In distress | A gentle reply saying plainly it is only a demo bot, suggesting a trusted person or a professional support service. It never gives medical advice and never claims to be a counsellor or crisis service. |

These are canned replies matched on simple words — not a real
mind, feelings, or understanding. A real connected bot would
need the same limits, and a human moderator in charge.


## Speed — replies right away, no delay

- Demo replies are **instant** — there are no `sleep` / `setTimeout`
  delays anywhere in `chatbot.py`. The full demo (28 messages)
  runs in about 0.05 seconds.
- Interactive mode (`--interactive`) replies immediately after
  you press Enter.
- In a real connected bot, live speed would depend on the
  platform's API (YouTube / Twitch / Kick) and the buyer's
  internet connection — not on this demo code. No claim is made
  that it is faster than any platform's own chat.

## How a developer would connect it for real

This kit is a starter template. Connecting it to a real stream is
real development work, and each platform is different:

| Platform | How a real bot connects | What the buyer needs |
|---|---|---|
| YouTube | YouTube Live Chat API (Google Cloud) | Their own Google account, API key / OAuth, a live stream |
| Twitch | Twitch IRC chat + EventSub, or the Twitch API — **already wired up in `twitch_setup.py`, see `TWITCH_SETUP.md`** | Their own Twitch account, OAuth token, a bot account |
| Kick | Kick API / chat (check Kick's current developer docs) | Their own Kick account, API key / OAuth, following Kick's rules |

Notes for a real connection:

- Never put a real API key or OAuth token in source code. Use
  environment variables or a secrets file that is never shared.
- Each platform has its own rules about bots, spam, rate limits,
  and moderation. Read and follow them — a bot that breaks them
  can get the account suspended.
- A real bot needs a server or a computer that stays online during
  the stream. This demo runs once, on sample data, and then stops.
- Keep a human moderator in charge. Automated moderation makes
  mistakes — review flagged messages by hand before acting.

## Honest limits

- Demo / educational only.
- No real YouTube, Twitch, or Kick connection is included.
- No API keys, OAuth tokens, or accounts are included.
- No guarantee of sales, income, or results. Test everything
  with sample data first.
- For the buyer's own use. Buyers may use it in their own streams,
  but may not resell the pack itself as their own work.

## What's new — stats, cooldown and top chatters

- **--stats**: run `python3 chatbot.py --demo --stats` for a full
  session breakdown — messages seen, bot replies (command, auto
  and empathetic), commands used, flags, unknown commands,
  cooldown skips, and chatters.
- **!stats** in chat (demo or interactive): shows the live session
  stats so far. **/stats** in interactive mode does the same.
- **!topchatters** in chat: lists the most active chatters in
  this demo session, most messages first. The demo list is at the
  end of every `--demo` run. In the included sample data every
  chatter sends one message, so the demo list is a tie — add more
  messages from the same chatters to your own chat file to see
  a ranked list.
- **5-second command cooldown (demo)**: the same chatter repeating
  the same command within 5 seconds is skipped, to prevent spam.
  The cooldown is set by `command_cooldown_seconds` in the config
  (default 5). Replies are still instant — there are no artificial
  delays anywhere.
