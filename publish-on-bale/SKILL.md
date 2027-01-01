---
name: publish-on-bale
description: Use when a Unity game should be published, set up, updated or taken live on Bale (بله, the Iranian messenger). Covers its bot (بازو) in BotFather, tokens, mini app links, channel and group, bot name, pictures and texts, web build and hosting, payment server, Bale wallet prices, weekly leaderboard posts, or moving from a test bot to the release bot.
---

# Publish a Unity game on Bale

Takes a game from "runs on Android" to "playable in Bale": package, web build, hosting, bot, channel, group, and the server when the game sells things. The game runs as a mini app: a web page that Bale opens from a bot.

| File | Use |
|---|---|
| `templates/BALE_SHEET.md` | Copy to the game's `Docs/Bale/BALE.md`: every name, text, link and status. Fill it first, keep it current |
| `reference/bale-web.md` | Exact buttons and traps in BotFather, channel and group screens |
| The README of `noname-oneup-bale` | Package setup, server config, setup command. It is the source for these; read the latest |

## Who does what

| The user | You |
|---|---|
| Signs in to Bale in Chrome | Everything in the sheet: draft names, texts, pictures, settings |
| Creates the bot («ساخت بازوی جدید»), because the reply shows the token | All bot settings after that, the channel, the group |
| Gets the wallet token («پرداخت در بازو») | The server's `config.json` with `env:NAME` in place of tokens |
| Buys the server and domain, pastes the tokens into the setup command's hidden prompt | The setup command ready to paste, the game's config, the build and its tests |
| Pays the test purchase | Checks that the item arrived |

**Tokens:** they live only in BotFather and on the server. Never ask for one in chat, type one, read one aloud, or put one in the game, the repo or a command line. If a token reaches the chat or git, tell the user to replace it with «بازیابی توکن» in BotFather. Never press «بازیابی توکن» or «حذف بازو» yourself: the first breaks the running server, the second deletes the bot.

**One approval for the setup:** show the filled sheet and get one clear yes for the public parts: names, usernames, texts, pictures, creating the channel and group, adding the bot as admin. That yes covers what the sheet lists. Ask again for anything not in it, and for every post or message to real people.

## Steps

Do them in order and tick each one in the sheet. Start at the first one that is not done: an existing bot, channel or group is used, never made twice.

### 1. Decide with the user
- **Test or release bot?** Start with a test bot; a release bot is made the same way at step 8.
- **Server or not?** Payments, cloud saves, counted invites, weekly leaderboard and bot posts need it. Without one the game still works and every price button shows the store warning. A server can be added later.
- **Prices in toman** for each product. The config takes **rials (toman × 10)**. A missing price becomes a question, never a guess.

### 2. Prepare the game
1. Bring in `noname-oneup-bale` and what its README lists, latest releases, through a branch and a PR.
2. Text through Unity Localization needs the localization package's web start scene, or a web build starts with no texts or fonts. An old project with its own copy of that code makes its own start scene.
3. Ads have no network in Bale: hide every "watch ad" offer in web builds.
4. Put the bot's username in `OneUp/Bale/Config`.
5. Build with the build pipeline's `BaleWeb` config and play the real build in Chrome: first screen, Persian text, tutorial, shop, a reload that keeps the save. The Editor does not show web faults.

### 3. Host the web build
- Any HTTPS host that sends no `X-Frame-Options`. For a test, GitHub Pages works: a **public** repo with the build in the root and an empty `.nojekyll`. Tell the user it is public and ask first. For release prefer a host in Iran.
- It holds only web files. GitHub Pages cannot run the payment server.
- Open the address in a browser before giving it to BotFather.

### 4. Create the bot
The user opens `@botfather` → «ساخت بازوی جدید», enters the name and a username from the sheet, and keeps the token private. They tell you only the username. Then set, using `reference/bale-web.md`:
1. Name, profile picture, description, welcome text, welcome picture (16:9), category «سرگرمی».
2. Main mini app button: the game's address.
3. Input bar button: the same address, text «باز کردن».
4. Direct link named `play`: gives `ble.ir/<bot>/play`.

### 5. Channel and group
1. Create both **public**, lowercase usernames, the game's icon, nobody added.
2. Add their links to the bot's description and welcome text.
3. Add the bot to the group from the bot's profile.
4. Add the bot to the channel. Bale only accepts it as an admin: leave posting and pinning on, turn off editing and deleting others' messages, adding members and editing channel info.

### 6. Check in Bale
Open the game three ways: main button, input bar button, direct link. Then play, open the shop, close and reopen to see the save. Ask the user to do the same on a real phone; a computer does not prove the phone.

### 7. Server
1. Write the game's `Docs/Bale/server-config.json` from the package's `config.example.json`: origin of the web address, products and prices in rials, `/start` text, weekly post, news chats. Compare its product ids with the game's store ids one by one; the setup command refuses wrong settings and missing prices.
2. The user needs an Ubuntu or Debian server and a domain already pointing to it. Give them the README's setup command ready to paste. It asks for the tokens, hidden.
3. Start with Bale's public **test wallet token** (in the payment section of docs.bale.ai): only the bot's owner can pay with it and no money moves.
4. In `OneUp/Bale/Config` turn on the server, enter its address and the game id, then build and upload again.
5. Check: `/start` gets the reply, prices show in toman, a test purchase gives the item, a purchase with the game closed right after paying arrives at the next start, a second device gets the save.

### 8. Go live
1. Repeat step 4 for the release bot and add it to the channel and group. Take the test bot out after the new one works.
2. Put the release bot's username and links in the game and server config. Replace every temporary price.
3. The user runs the setup command again and enters the real tokens. **A changed token needs a changed name:** setup keeps a token it already has, so name them `MY_GAME_TEST_BOT_TOKEN` and `MY_GAME_BOT_TOKEN`, and the same for the wallet.
4. Build, upload, and repeat the checks of steps 6 and 7 with one small real purchase by the user.

## Report
End every session with what is done, what the user must do next, and what was **not** tested. Real phone, real payment and a real group post stay "not tested" until someone did them.

## Common mistakes

| Mistake | Instead |
|---|---|
| Typing into BotFather as soon as the menu was clicked | Wait for its question, take a screenshot, then type |
| Clicking a place where a button was before | Each menu moves the buttons, and delete sits next to back. Look first |
| Prices entered in toman | Rials, toman × 10 |
| Testing the direct link in a normal browser | It says "chat not found" there. Click it inside Bale |
| Two programs reading one bot's messages | One server per bot, no webhook |
| Calling it published because the build works | It is published when step 6 passes inside Bale |
