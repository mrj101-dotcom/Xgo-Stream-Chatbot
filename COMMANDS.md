# Stream Chatbot Commands — YouTube / Twitch / Kick

All 20 commands work the same on YouTube, Twitch and Kick in this
demo. In a real connected bot, a developer would need to wire each
command to the platform's own chat API (see README.md).

| Command | What it does (demo) |
|---|---|
| `!hello` | Greets the chatter and welcomes them to the stream. |
| `!song` | Shows the current song (demo track). |
| `!uptime` | Shows how long the stream has been live (demo: 42 minutes). |
| `!socials` | Lists the streamer's social links (demo text). |
| `!rules` | Shows the chat rules. |
| `!commands` | Lists all 20 commands. |
| `!discord` | Points to the community Discord (demo, no real link). |
| `!merch` | Says merch is coming soon (demo). |
| `!donate` | Says donations are not set up in this demo. |
| `!clip` | Saves a demo clip note for the current stream (in memory + `clips.txt`); no real clip is made, no platform API is called. |
| `!clips` | Lists the demo clip notes saved this session. |
| `!lurk` | Thanks a lurker — no need to chat. |
| `!hype` | Prints a hype message. |
| `!quote` | Prints a demo quote: "Sky's the limit." — Joel Garland |
| `!weather` | Shows demo weather for Coolum Beach (not live). |
| `!time` | Says stream time is demo time — check your own clock. |
| `!game` | Shows today's stream title. |
| `!follow` | Thanks the chatter for following (demo — no real follow). |
| `!raid` | Raid hype message (demo). With a name — `!raid ByronBayBen` — it links to that streamer's Twitch channel. |
| `!shoutout` | Shoutout to the community (demo). With a name — `!shoutout CoolumCoastWalks` — it links to that streamer's Twitch channel: `https://twitch.tv/CoolumCoastWalks`. Without a name it shouts out the whole community. See `STREAMERS.md` for the demo streamer-friends list. |
| `!so` | Short for `!shoutout` — same link reply. |
| `!poll` | Starts a demo poll — votes are not counted. |
| `!bet` | Says bets are not open in this demo. |
| `!help` | Points the chatter to `!commands`. |

Note: that is 22 rows in the table above, because `!commands` and
`!help` are both listed — the 20 named commands are `!hello`,
`!song`, `!uptime`, `!socials`, `!rules`, `!discord`, `!merch`,
`!donate`, `!clip`, `!lurk`, `!hype`, `!quote`, `!weather`, `!time`,
`!game`, `!follow`, `!raid`, `!shoutout`, `!poll`, and `!bet`
(`!so` is a short alias for `!shoutout`).

Unknown commands (for example `!helo`) get a polite reply:
"Unknown command — try !commands."

## Community — interacting with other streamers

The bot helps the community interact with other streamers:

- `!shoutout <streamer>` — sends a link to that streamer's
  Twitch channel, e.g. `!shoutout CoolumCoastWalks` →
  `https://twitch.tv/CoolumCoastWalks`. See `STREAMERS.md`
  for the demo streamer-friends list (made-up names only).
- `!raid <streamer>` — raid hype plus the same link, e.g.
  `!raid ByronBayBen`.
- `!lurk` — thanks a lurker, no need to chat.
- `!hype` — a hype message for the whole chat.
- **Welcome message** — when a new chatter joins a live Twitch
  channel, the bot (via `twitch_setup.py`) welcomes them once:
  "Welcome in, <name>! Glad you're here — type !commands to
  see what GarlandBot can do, and be kind in chat." Use
  `--no-welcome` to turn join welcomes off. In the demo there
  are no join events, so no welcome is shown there.

Only shout out or raid streamers who are happy to be shouted
out, and never use these commands to spam or advertise without
permission. A human moderator stays in charge.

## Auto-replies to normal chat (not just `!commands`)

The bot also replies when nobody types a `!command`:

| Chatter says… | Bot replies… |
|---|---|
| `hi` / `hello` / `hey` / `good morning` | A warm greeting, and points to `!commands`. |
| `how are you?` | "Doing great, thanks for asking! … how about you?" |
| `what game is this?` | Today's stream title. |
| `when do you stream?` | Demo schedule — check the channel page for real times. |
| `what are the rules?` | The chat rules. |
| `lets go` / `gg` / `wow` / `great stream` | "Let's gooo! Thanks for the hype!" |
| `thanks` / `thank you` | "You're welcome — thanks for being here!" |

## Empathy replies (see `PERSONALITY.md`)

Canned supportive replies, matched on simple words — not a real
mind, feelings, or understanding:

| Chatter sounds… | Bot replies… |
|---|---|
| Sad / down / lonely / bad day | "That sounds tough — I'm sorry you're having a hard day. Take your time, there's no rush here." |
| Stressed / anxious / overwhelmed | "That sounds like a lot to carry right now. … you've got this, one step at a time." |
| Frustrated / angry | "I hear you — that sounds really frustrating. It's okay to feel that way." |
| Happy / excited / great news | "That's wonderful — so glad to hear it! … we're celebrating with you." |
| In distress | A gentle reply saying plainly it is only a demo bot, suggesting a trusted person or a professional support service. Never medical advice, never a counsellor or crisis service claim. |

## !stats and !topchatters (new in this upgrade)

| Command | What it does (demo) |
|---|---|
| `!stats` | Shows the live session stats: messages seen, bot replies (command / auto / empathetic), commands used, flags, unknown commands, cooldown skips, and chatters. Also available as `--stats` on the command line and `/stats` in interactive mode. |
| `!topchatters` | Lists the most active chatters in this demo session, most messages first. In the included sample data every chatter sends one message, so the list is a tie — add repeat messages from the same chatters to see a ranked list. |

## 5-second command cooldown (demo)

The same chatter repeating the same command within 5 seconds is skipped, to prevent spam (demo only — no reply is sent for the skipped command). The cooldown is `command_cooldown_seconds` in the config (default 5). Replies are still instant — there are no artificial delays.
