# STRATCOM Edition (EAM Monitor)

The **STRATCOM Edition** turns Blipscope into an **EAM monitor** — a desk readout for the U.S. Air Force [High Frequency Global Communications System (HFGCS)](https://en.wikipedia.org/wiki/High_Frequency_Global_Communications_System) and the **Emergency Action Messages (EAMs)** and **Skyking** broadcasts that move across it. (STRATCOM — [U.S. Strategic Command](https://en.wikipedia.org/wiki/United_States_Strategic_Command) — is the authority these messages are issued under.) Instead of plotting aircraft, the screen becomes a command-console display of the latest traffic, how busy the net is, recent Skyking codewords, HF propagation, and more.

It's a **separate firmware build** for the same Blipscope hardware: flash the EAM firmware and the device boots into the monitor instead of the radar. Everything else you already know carries over — Wi-Fi setup, the web config page, persistent storage, over-the-air updates, and ntfy alerts. The big round AMOLED is its natural home, but it scales to any Blipscope display.

> **Where the data comes from.** The EAM build is feed-agnostic: it polls one backend service (set by URL in config) that has already collected and normalised the EAM / Skyking / propagation / launch data. The device itself doesn't run an SDR or decode HF — it displays what the feed reports. The one exception is the optional [command-post watch](#-command-post-watch), which can query your own OpenSky account directly.

## 🖥️ The screens

The monitor cycles automatically through the screens below, pausing on whichever you swipe to. Swipe **left / right** to move between them; a screen whose feed has no data is skipped until there's something to show, and each one degrades gracefully — if its endpoint is empty or unreachable it simply says so.

| Screen | What it shows |
|---|---|
| **📟 Ticker** | The latest EAM. A header line gives the frequency, how long ago it was heard, and its length; the body is the message broken into its phonetic groups, one per line, auto-scrolling if it's long. A fresh message flashes **NEW** and resets the "time ago". A **Skyking** broadcast shows the word **SKYKING** and its codeword instead of a body. A questionable copy is flagged "± copy?". |
| **📈 Tempo** | How many EAMs have gone out today versus the normal baseline, drawn as a dial, labelled **normal / elevated / high** with a ratio like "~3× normal". A restrained colour shift, not a klaxon. |
| **🔤 Codewords** | Recent Skyking codewords, with the ones that are **new to your device** marked, and a running "seen this month" count. |
| **🛩️ Command post** | Whether an airborne command post (E-4B "Nightwatch" / E-6B Mercury) is currently broadcasting — its type, callsign, and rough bearing/distance when a position is known. See below. |
| **📻 Propagation** | The best HFGCS frequency to listen on right now and why, plus the solar flux index and K-index. Credits the solar-data source. |
| **🚀 ICBM window** | The next scheduled missile-test ("Glory Trip") window — designation, a live **T‑** countdown to the window opening, and the site. Hidden when nothing is upcoming. |
| **🕑 Zulu clock** | The idle screen — a six-digit red seven-segment **UTC** clock (HH:MM:SS, 24-hour), drawn as real segments so it reads like an LED panel. Honours the [auto-dim](https://github.com/Valar-Systems/Blipscope/wiki/Clock-and-Brightness) at night, the same as the radar. Between ticks it can also rotate a brief ambient stat — today's EAM count and the longest quiet gap — and an optional bundled "this day in strategic history" line. |

*An experimental number-stations / shortwave-oddities screen also exists as a backend source, wired up but disabled by default.*

## 🛩️ Command-post watch

The command-post screen tracks whether an [airborne command post](https://en.wikipedia.org/wiki/National_Emergency_Airborne_Command_Post) is up. You choose where that comes from:

| Source | What it does | Setup |
|---|---|---|
| **adsb.lol — via the feed** *(default)* | The backend reports command-post status for you, already normalised. | None. |
| **OpenSky — your account** | Your device queries [OpenSky](https://opensky-network.org) **directly** for a hex watchlist (seeded with the E-4B aircraft; add E-6B as you like). | Enter your own OpenSky client ID and secret. |

The OpenSky option uses **your** credentials only — the query goes straight from your device to OpenSky, never through the feed backend, and there is no shared key. Select it but leave the credentials blank and the screen just says it needs them, making no calls at all.

> This watch can only see aircraft that are **transmitting ADS-B**. A command post airborne with its transponder off won't appear — "none broadcasting" isn't the same as "none up".

## 🚨 Alerts

The EAM monitor can push phone notifications via [ntfy](https://ntfy.sh) (see **[[Alerts and Watchlist]]** for how ntfy works). Set a topic and pick which of three triggers fire — each independently toggleable:

- **New EAM** — a fresh message hits the ticker.
- **Tempo elevated/high** — the day's EAM count crosses up into the elevated or high band.
- **Command post airborne** — the watch flips from "none up" to airborne.

Leave the topic blank to disable all alerts.

## 📓 Logbook

The monitor keeps a small log (persisted across reboots) of the EAMs and codewords it has seen. That's what powers the "new to this device" codeword marks and the running counts. It's bounded, so it never fills the device's storage.

## ⚙️ Configuration

Everything is set from the same web page as the radar — **[[Configuration Reference]]** explains how to open it. The EAM build's page offers:

| Setting | Description |
|---|---|
| **EAM feed base URL** | The backend the device polls. |
| **Latitude / Longitude** | Optional — used for the propagation day/night localisation, the command-post bearing/distance, and the solar [auto-dim](https://github.com/Valar-Systems/Blipscope/wiki/Clock-and-Brightness). |
| **Command-post source** | *adsb.lol via the feed* (default) or *OpenSky — your account*, with the OpenSky client ID / secret and ICAO24 watchlist shown when OpenSky is selected. |
| **ntfy.sh topic + triggers** | Phone-alert topic and the three per-trigger toggles. |
| **Palette** | Green or amber command-console colours. |
| **Clock colon blink** | Blink the Zulu clock's colons (default steady). |
| **Refresh** | How often the device polls — Normal, Relaxed, or Battery (progressively slower). |
| **Brightness / Auto-dim** | The same backlight and night-dim controls as the radar. |
| **Screens** | Which screens appear and in what order — a comma-separated list you can edit (omit one to hide it). |

Changes apply live on **Save**, with no reboot — same as the radar.

## ⬆️ Getting it & updates

The EAM monitor is its own firmware image on its **own update channel**, so a device set up as an EAM monitor only ever pulls EAM firmware (and a radar device only pulls radar firmware) — the two never cross. Over-the-air updates otherwise work exactly as on the radar; see **[[Firmware Updates]]**.

## Related

- **[[Configuration Reference]]** — opening the web config page
- **[[Alerts and Watchlist]]** — how ntfy phone alerts work
- **[[Clock and Brightness]]** — the auto-dim the Zulu clock honours
- **[[Network and Setup]]** — Wi-Fi setup and OpenSky accounts
