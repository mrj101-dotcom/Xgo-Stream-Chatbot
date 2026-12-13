# Xgo Stream Chatbot — YouTube / Twitch / Kick

**Price: US$49 one-off — By Joel Garland — Xgo AI**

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

**Going live for real, step by step: [`TWITCH_LIVE.md`](TWITCH_LIVE.md)**
— with a tick-off checklist in
[`TWITCH_LIVE_CHECKLIST.md`](TWITCH_LIVE_CHECKLIST.md).
Full technical reference: **`TWITCH_SETUP.md`**.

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
Xgo Stream Chatbot — SIMULATED demo data only.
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

## Gemini — optional AI replies (your own key)

This product is Gemini-ready — see `API.md` for the correct Google Gemini API.

- **What Gemini can do:** multimodal text, image, audio and video understanding, 1,048,576-token context, and fast replies with `gemini-3.8-flash`. With your own key wired in, the bot could write free-form replies to chat — greetings, questions, hype and shoutouts — instead of picking from the canned list, while the moderation flags and cooldown stay as they are.

- **Gemini 3 models (Dec 2026):** default `gemini-3.8-flash` — 1,048,576 token context, 64,000 token output, multimodal text/image/audio/video input, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026. Pro option `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers. Gemini 3 Flash Preview — $0.50/$3.00, 1M context.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

- **What you need:** your own Gemini API key from Google AI Studio, set as `GEMINI_API_KEY` (or in `config.json` under `gemini`: model `gemini-3.8-flash`, endpoint `https://generativelanguage.googleapis.com/v1beta`). No key is included.
- **Honest limits:** this product does not beat Gemini on raw capability, model size or scale — Gemini is Google's large model; this is a small, simple starter template. The demo still runs offline with canned replies until you wire the API in yourself, and Gemini use is billed by Google under your own account. What it honestly offers instead: an offline demo, a one-off price with no subscription, and a kit made to help people.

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

## What's new in v1.3.2 (Dec 2026)

- Gemini upgraded to Gemini 3: default model `gemini-3.8-flash` (1,048,576 token context, 64,000 token output, multimodal text/image/audio/video), pro option `gemini-3-pro`. No Gemini 5 exists as of Dec 2026. Prices and honest limits unchanged.

## What's new in v1.3.1

- Gemini API readiness: the correct Google Gemini API is documented (`API.md`), with an empty `gemini` block in `config.example.json` — model `gemini-3.8-flash`, endpoint `https://generativelanguage.googleapis.com/v1beta`. Bring your own key from Google AI Studio; no key is included.
- Honest limits updated: this product does not claim to beat Gemini on raw capability, model size or scale.
- Price unchanged: US$49 one-off.

## Future-proofing (v1.3.2 — Dec 2026)

- **Version:** 1.3.2. Python tools print it with `--version`; HTML products carry it in this README and in a comment at the top of the file.
- **New in v1.3.0:** `--demo` now works from any folder (sample chat is resolved next to the file); `config.json` next to the file is found from any folder; realistic output wording; honest limits stay in this README.
- **How to run it:** python3 chatbot.py --demo (offline) or python3 chatbot.py --interactive. Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files in this folder, re-run the demo / checks above, then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** If Twitch / YouTube / Kick change their chat APIs: update the matching *_setup.py (twitch_setup.py for Twitch) and TWITCH_SETUP.md, keep your token in an environment variable, never in code, and re-run --dry-run. The demo and interactive modes need no account and keep working even if a platform changes.
- **No API keys included:** No key, token, password or account is included in this product. Any live connection needs the buyer's own key/token, kept in an environment variable or in their own config file — never in the code, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform, a model provider or a browser changes. That is the part to re-test first.

## Own mind — how it replies to chat

Joel asked for this bot to have its own mind, so it responds to other
chatting — not just `!commands`.

- **Normal chat:** It replies to greetings ("hi", "hello", "hey"), questions ("how are you", "what game is this", "when do you stream", "what are the rules"), hype ("let's go", "gg", "wow", "great stream") and thank-yous — not just commands.
- **Empathy / feelings:** It looks for simple words, not real feelings, and gives a warm, canned, supportive reply: sad / down / lonely, stressed / anxious / overwhelmed, frustrated / angry, and happy / excited / good news. If a message sounds like someone is in distress, it answers gently, says plainly it is only a demo bot, and suggests talking to a trusted person or a professional support service. It never gives medical advice.
- **Community:** It welcomes new chatters, and `!shoutout` / `!raid` send a link to another streamer's channel.
- **Instant:** Replies are instant in the demo — no delays.
- **Sounds human:** Replies are varied and natural — contractions, short sentences, different wording each time — like chatting with a real person. But it is canned human-style replies, not a real human: the bot picks from a short list of pre-written replies.

**Honest note:** This is canned human-style replies, not a real mind,
not real feelings, and not a real human. The bot does not understand feelings, does not feel anything,
and is not a counsellor, therapist or crisis service. The persona is
written down in `PERSONALITY.md` so a buyer can read it and edit the
replies in plain text. Demo only — it does not read a real live chat
until the buyer connects it with their own account and key, following
that platform's rules.

## New: !clip saves a demo clip note

`!clip` saves a demo clip note for the current stream (in memory and in `clips.txt` next to `chatbot.py`), and `!clips` lists the clips saved this session. No real clip is made and no platform API is called — a real connected bot would call the platform's clip API instead.

**API-ready — works offline as a demo now, connect your own API key to go live.** See `API.md` for the correct API, endpoint, and what you need to supply. No keys are included.
