# Seismic Edition

Blipscope can also run as a live **earthquake radar**. It's built on the same polar view as the [Aviation Edition](https://github.com/Valar-Systems/Blipscope/wiki), but instead of aircraft it plots **earthquakes** by bearing and distance around your location — straight from the **keyless [USGS](https://earthquake.usgs.gov) feed**.

It's a **separate firmware build** for the same Blipscope hardware: flash the Seismic firmware and the device boots into the quake radar instead of the flight radar. Everything else you already know carries over — Wi‑Fi setup, the web config page, persistent storage, over‑the‑air updates, and ntfy alerts.

> **Where the data comes from.** The Seismic Edition talks **directly to the USGS earthquake API** (the [FDSN event query](https://earthquake.usgs.gov/fdsnws/event/1/) service) — there is **no backend and no API key**, USGS data is open. It runs **two** bounded queries: a **worldwide "recent significant"** sweep and a **radius‑bounded "near me"** query, so a large quake on the far side of the planet and a small one down the road both show up. It polls gently (one request in flight at a time, each query on its own timer with backoff) and keeps the last good readings, so a momentary network hiccup never blanks the screen. An optional feed‑base URL can be set in config, but it's empty by default — the device goes direct to USGS.

## 🖥️ The screens

The Seismic Edition mirrors the **Aviation radar**: three **swipe‑able** screens with a tap‑to‑inspect detail card. Swipe **left / right** to move between them; on the radar or list, **tap a quake** to open its card.

| Screen | What it shows |
|---|---|
| **🌐 Radar** | A polar plot of recent earthquakes around your location, by **bearing and distance**, sized and coloured by **magnitude**. Unlike the aircraft radar this uses **static range rings** rather than a moving sweep — quakes are events, not contacts to track. The most significant nearby quake is highlighted. |
| **📋 List** | Every recent quake in range as a scrollable list — magnitude, place name, and how long ago each struck — newest first. Tap a row to open its detail card. |
| **📊 Stats** | At‑a‑glance figures: the largest quake in the window, counts by magnitude band, and recent activity, so you can read the overall picture without inspecting individual events. |
| **🔎 Detail card** | Tap any quake (on the Radar or List) for a card with its **magnitude**, **depth**, **place name**, distance and bearing from you, and **how long ago** it occurred. A **tsunami** flag is called out when USGS marks the event. |

## 🚨 Alerts

The Seismic Edition can push phone notifications via [ntfy](https://ntfy.sh) (see **[[Alerts and Watchlist]]** for how ntfy works). Set a topic and pick which triggers fire — each independently toggleable, and all **seeded at boot** so the existing backlog of quakes never pings you, only fresh ones:

- **Big quake worldwide** — any quake at or above a magnitude you choose (default **M ≥ 6.0**), anywhere on Earth.
- **Quake near me** — a quake at or above a lower magnitude (default **M ≥ 4.0**) inside your radius.
- **Tsunami‑flagged** — any event USGS tags with a tsunami advisory.

Leave the topic blank to disable all alerts.

## ⚙️ Configuration

Everything is set from the same web page as the radar — **[[Configuration Reference]]** explains how to open it. The Seismic build's page offers:

| Setting | Description |
|---|---|
| **Location** | Latitude / longitude — the centre of the radar, the centre of the "near me" query, and the basis for the day/night [auto‑dim](https://github.com/Valar-Systems/Blipscope/wiki/Clock-and-Brightness). |
| **Minimum magnitude** | The smallest quake to show (default **2.5**) — raise it to cut noise, lower it to catch micro‑quakes. |
| **Radius** | How far the "near me" query reaches, in km (default **500**). |
| **ntfy.sh topic + triggers** | Phone‑alert topic and the three per‑trigger toggles, each with its own magnitude threshold (big worldwide / near me / tsunami). |
| **Feed base URL** | Optional backend to poll instead of USGS. Empty by default — the device goes direct. |
| **Palette / Brightness / Auto‑dim** | The console colour theme and the same backlight and night‑dim controls as the radar. |

Changes apply live on **Save**, with no reboot — same as the radar.

## ⬆️ Getting it & updates

The Seismic Edition is its own firmware image on its **own update channel**, so a device set up as Seismic only ever pulls Seismic firmware (and a radar device only pulls radar firmware) — the products never cross. Over‑the‑air updates otherwise work exactly as on the radar; see **[[Firmware Updates]]**.

## Related

- **[[Configuration Reference]]** — opening the web config page
- **[[Alerts and Watchlist]]** — how ntfy phone alerts work
- **[[Screens and Gestures]]** — the swipe/tap model this edition shares with the radar
- **[[Clock and Brightness]]** — the auto‑dim this edition honours
- **[[Network and Setup]]** — Wi‑Fi setup
- **[[Space Edition]]** · **[[Birding Edition]]** · **[[STRATCOM Edition|EAM Monitor]]** — its sibling editions
