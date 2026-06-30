# Space Edition (Spacescope)

Blipscope can also run as **Spacescope** — a desk window onto live **space data**. Instead of plotting aircraft, the round screen becomes a small mission console: where the **ISS** is right now, a **T‑minus countdown** to the next rocket launch, and a **geomagnetic gauge** that tells you when the aurora is stirring.

It's a **separate firmware build** for the same Blipscope hardware: flash the Spacescope firmware and the device boots into the space monitor instead of the radar. Everything else you already know carries over — Wi‑Fi setup, the web config page, persistent storage, over‑the‑air updates, and ntfy alerts. The big round AMOLED is its natural home.

> **Where the data comes from.** Spacescope talks **directly to free, public space APIs** — there is **no backend and no API key baked in**. Out of the box it pulls the ISS position from [wheretheiss.at](https://wheretheiss.at), the next launch from [RocketLaunch.Live](https://www.rocketlaunch.live), and the planetary K‑index from [NOAA SWPC](https://www.swpc.noaa.gov). It polls gently (one request in flight at a time, each feed on its own timer with backoff) and keeps the last good reading, so a momentary network hiccup never blanks the screen. An optional Valar space‑feed backend can be set by URL in config for a later stage, but it's empty by default.

## 🖥️ The screens

The monitor cycles automatically through the screens below, pausing on whichever you swipe to. Swipe **left / right** to move between them; a screen whose feed hasn't landed yet is skipped until there's something to show, and each one degrades gracefully — if a reading is missing it simply says so.

| Screen | What it shows |
|---|---|
| **🛰️ ISS tracker** | A north‑polar "globe" — the North Pole at the centre, the equator a mid‑ring, the South Pole the rim — with the **International Space Station** plotted from its live latitude and longitude. A label shows whether the station is **SUNLIT** or **ECLIPSED** (in Earth's shadow), plus its current **altitude** and **ground speed**. |
| **🚀 Launch T‑minus** | The **next rocket launch**: the provider (e.g. SpaceX) and vehicle (e.g. Falcon 9) up top, a big live **T‑ countdown** in the middle, and the mission and pad below. The countdown ticks locally from the NTP clock — only the launch instant comes from the feed — so it stays smooth between polls. When only a rough date is known it shows **"NET"** (no earlier than) that date instead of a second‑by‑second clock. |
| **🧲 Geomagnetic Kp** | A 270° **aurora gauge** for the planetary **Kp index** (0–9), the standard measure of geomagnetic activity. The needle is colour‑coded and labelled **QUIET → UNSETTLED → ACTIVE → G1–G5** (NOAA's storm scale), with a small **sparkline** of the recent trend in the open bottom of the dial. Higher Kp means the aurora is brighter and reaches further from the poles — a glance tells you if tonight is worth looking up. |
| **✨ Splash** | A starfield welcome card ("**SPACESCOPE** — a desk window into everything above you") shown on a cold start, only until the first live feed lands. |
| **🕑 Zulu clock** | The idle screen — a **UTC** clock (HH:MM:SS, 24‑hour). Honours the [auto‑dim](https://github.com/Valar-Systems/Blipscope/wiki/Clock-and-Brightness) at night, the same as the radar. |

> **Beyond the five above.** Spacescope is built so each new screen is purely additive — a feed plus a draw routine — and a whole console has since landed: a **Deep Space Network** "who's talking to which probe right now" board, **deep‑space‑probe** distances (Voyager and friends), **solar‑flare** (GOES X‑ray) activity, **ISS visible‑pass** predictions, a **star map**, **asteroid** flybys, **Moon** phase, and **eclipse** countdowns. (This page documents the core five in detail; the rest follow the same swipe‑to‑navigate model.) Next on the roadmap: a **Skywatch** sky‑dome plotting *every* satellite passing overhead — bright passes and Starlink trains, not just the ISS — from the same on‑device orbital propagator the ISS‑pass screen already uses.

## 🚨 Alerts

Spacescope can push phone notifications via [ntfy](https://ntfy.sh) (see **[[Alerts and Watchlist]]** for how ntfy works). Set a topic and pick which triggers fire — each independently toggleable:

- **Launch imminent** — a tracked launch crosses **T‑10 minutes** and again at **T‑1 minute**, so you can tune into the stream in time.
- **Aurora likely** — the Kp index climbs into storm territory (high Kp), so you know to check the sky.

Leave the topic blank to disable all alerts. (Solar‑flare and ISS‑pass alerts are reserved for the screens that add those feeds.)

## ⚙️ Configuration

Everything is set from the same web page as the radar — **[[Configuration Reference]]** explains how to open it. The Spacescope build's page offers:

| Setting | Description |
|---|---|
| **Space feed base URL** | Optional backend to poll instead of the public APIs. Empty by default — the device goes direct. |
| **Latitude / Longitude** | Used for the day/night [auto‑dim](https://github.com/Valar-Systems/Blipscope/wiki/Clock-and-Brightness), and reserved for the location‑aware screens on the roadmap (ISS passes, local aurora visibility). |
| **ntfy.sh topic + triggers** | Phone‑alert topic and the per‑trigger toggles (launch, aurora). |
| **Palette** | The console colour theme. |
| **Refresh** | How often the device polls — progressively slower options trade freshness for a quieter network and lower power. |
| **Screens** | Which screens appear and in what order — a comma‑separated list you can edit (omit one to hide it). |
| **Brightness / Auto‑dim** | The same backlight and night‑dim controls as the radar. |

Changes apply live on **Save**, with no reboot — same as the radar.

## ⬆️ Getting it & updates

Spacescope is its own firmware image on its **own update channel**, so a device set up as Spacescope only ever pulls Spacescope firmware (and a radar device only pulls radar firmware) — the products never cross. Over‑the‑air updates otherwise work exactly as on the radar; see **[[Firmware Updates]]**.

## Related

- **[[Configuration Reference]]** — opening the web config page
- **[[Alerts and Watchlist]]** — how ntfy phone alerts work
- **[[Clock and Brightness]]** — the auto‑dim the Zulu clock honours
- **[[Network and Setup]]** — Wi‑Fi setup
- **[[STRATCOM Edition|EAM Monitor]]** — Spacescope's sibling edition
