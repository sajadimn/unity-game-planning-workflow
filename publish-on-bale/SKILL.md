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
| Says yes to the sheet | Creates the bot, its settings, the channel, the group |
| Copies the bot token and gets the wallet token («پرداخت در بازو») when there is a server | The server's `config.json` with `env:NAME` in place of tokens |
| Buys the server and domain, pastes the tokens into the setup command's hidden prompt | The setup command ready to paste, the game's config, the build and its tests |
| Pays the test purchase | Checks that the item arrived |

**Tokens:** they live only in BotFather and on the server. Never ask for one in chat, type one, read one aloud, or put one in the game, the repo or a command line. If a token reaches the chat or git, tell the user to replace it with «بازیابی توکن» in BotFather. Never press «بازیابی توکن» or «حذف بازو» yourself: the first breaks the running server, the second deletes the bot.

**One approval for the setup:** show the filled sheet and get one clear yes for the public parts: names, usernames, texts, pictures, creating the bot, channel and group, adding the bot as admin. That yes covers what the sheet lists. Ask again for anything not in it, and for every post or message to real people.

## Steps

Do them in order and tick each one in the sheet. Start at the first one that is not done: an existing bot, channel or group is used, never made twice.

### 1. Decide with the user
- **Test or release bot?** Start with a test bot; a release bot is made the same way at step 8.
- **Server or not?** Payments, cloud saves, counted invites, weekly leaderboard and bot posts need it. Without one the game still works and every price button shows the store warning. A server can be added later.
- **Prices in toman** for each product. The config takes **rials (toman × 10)**. A missing price becomes a question, never a guess.

### 2. Prepare the game
All of it on a branch, as a PR.
1. **Unity:** the project's Editor version needs its Web Build Support module. Ask before installing it.
2. **Packages**, latest releases, each with the dependencies its README lists:

   | Package | Gives |
   |---|---|
   | `noname-oneup-bale` | Player, invites, web page, the server, saves, weekly list |
   | `noname-oneup-build-pipeline` | `Web_Bale` and `Dev_Bale` builds, smaller textures, start scene first |
   | `noname-oneup-marketplace` | Bale wallet as a store, when the game sells things |
   | `noname-oneup-localization` | Web start scene, when the game uses Unity Localization |

   An older game that has one of these as its own code keeps it: list what is missing for web and ask the user.
3. **Settings:** the bot's username in `OneUp/Bale/Config`; the `BALE` define in the build config; `priceType` IRR in `BaleStoreConfig`.
4. **Start scene:** create it from `OneUp/Localization`. Without it a web build starts with no texts or fonts.
5. **Game code:**

   | Part | What the game does |
   |---|---|
   | Ads | Hides every "watch ad" offer in web builds: Bale has no ad network |
   | Shop | Uses the same store ids in Bale. Without a price the button shows the store warning and can't be pressed |
   | Waiting | No `Task.Delay` and no synchronous loading: both hang or fail on the web |
   | Cloud save (server) | Lists its save files for `BaleSaves`, loads the newer one at start, shows `BaleSaveQuestion`. What was paid for survives either answer |
   | Weekly list (server) | Sends its points to `BaleWeeklyList` and shows the rows on a page |
   | Late purchases (server) | Gives the item when the purchase arrives at the next start |

   Write the server parts now even if the server comes later: they stay off while the config has no server.
6. **Build** `Web_Bale` and play the real build in Chrome: first screen, Persian text, tutorial, shop, a reload that keeps the save. The Editor does not show web faults.

### 3. Host the web build
- Any HTTPS host that sends no `X-Frame-Options`. For a test, GitHub Pages works: a **public** repo with the build in the root and an empty `.nojekyll`. Tell the user it is public and ask first. For release prefer a host in Iran.
- It holds only web files. GitHub Pages cannot run the payment server.
- Open the address in a browser before giving it to BotFather.

### 4. Create the bot
After the yes, create it with the name and username from the sheet. BotFather's reply shows the token, so follow "Creating a bot" in `reference/bale-web.md` exactly: it keeps that message off your screen. The user copies the token from BotFather themselves when the server is set up. Then set:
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
