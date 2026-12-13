# Twitch Live Checklist — Xgo Stream Chatbot

Tick each box off as you go. Do **not** write your OAuth token
here — the token goes only in your own terminal, as an
environment variable, and never in a file or in chat.

## Before you go live

- [ ] My Twitch channel name (lower case, no `#`): ____________________
- [ ] Bot account name (separate Twitch account): ____________________
- [ ] Python 3 installed — checked with `python3 --version`
- [ ] This folder unzipped, with `chatbot.py` and `twitch_setup.py` in it
- [ ] Demo tried first: `python3 chatbot.py --demo` works
- [ ] Interactive mode tried: `python3 chatbot.py --interactive` works

## Bot account

- [ ] Bot account created on https://www.twitch.tv/ (separate from my main account)
- [ ] Logged in to the bot account once
- [ ] Bot made a moderator in my channel: typed `/mod <bot-name>` in my channel chat

## Token — keep it secret

- [ ] OAuth token got from https://twitchapps.com/tmi/ **as the bot account**
- [ ] Token starts with `oauth:`
- [ ] Token stored somewhere safe (for example a password manager)
- [ ] Token **not** shared with anyone, **not** put in code, **not** put in chat

## Environment variables (same terminal you run the bot from)

- [ ] `TWITCH_OAUTH_TOKEN` set (from the environment only, never printed)
- [ ] `TWITCH_BOT_NAME` set to my bot account name
- [ ] `TWITCH_CHANNEL` set to my channel name (lower case, no `#`)

## Dry-run (no connection)

- [ ] Ran `python3 twitch_setup.py --dry-run`
- [ ] Dry-run shows the right bot name and channel
- [ ] Dry-run shows no setup problems (or I fixed them first)
- [ ] Example replies look right, including `!shoutout`

## Go live

- [ ] Ran `python3 twitch_setup.py` (terminal stays open while streaming)
- [ ] Bot joined my channel
- [ ] A human moderator is watching for the first test

## Test in my own channel

- [ ] `!hello` — bot answers right away
- [ ] `!song` — bot answers
- [ ] `!commands` — bot answers
- [ ] Normal chat — `hi` / `lets go` — bot replies
- [ ] `!shoutout CoolumCoastWalks` — bot replies with a Twitch link
- [ ] `!raid ByronBayBen` — bot replies with a raid link
- [ ] Kind message — `feeling really sad today` — warm, canned reply, no medical advice
- [ ] Terminal log — flagged messages are logged only, no timeouts or bans

## If it does not reply

- [ ] Checked the terminal for errors
- [ ] Checked the bot is a moderator (`/mod`)
- [ ] Checked slow mode / follower-only mode is not blocking it
- [ ] Checked the token is fresh and belongs to the **bot** account
- [ ] Checked `TWITCH_CHANNEL` is my channel name, lower case, no `#`
- [ ] Did **not** post my token anywhere while asking for help

## Stop

- [ ] I know how to stop it: press **Ctrl+C** in the bot terminal, or close the terminal
- [ ] I know how to go live again: set the three variables again, then run `python3 twitch_setup.py`

## After the stream

- [ ] Bot stopped (terminal closed / Ctrl+C)
- [ ] If the token ever leaked, I got a new one at once and deleted the old one

---

Full guide: `TWITCH_LIVE.md`. Technical reference: `TWITCH_SETUP.md`.
