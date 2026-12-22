# Valar Scopes Wiki

**Blipscope** is a tiny desk flight radar: an ESP32-S3 driving a round touch display, with aircraft plotted around your location from public ADS‑B data, tap‑to‑inspect detail cards, a spotting logbook, and overhead alerts.

This wiki is the full reference for everything Blipscope does. Use the sidebar, or jump in below.

## Blipscope (Aviation) — features at a glance

| | Feature |
|---|---|
| 🔧 | **[[Assembly]]** — build the DIY Kit: every step with a picture, plus a printable PDF |
| 📡 | **[[Radar Display]]** — live radar with sweep, directional aircraft, fading trails, altitude colours, and auto-highlighting of the nearest/highest/fastest contacts |
| ✈️ | **[[Aircraft Details]]** — tap any aircraft for a detail card with photo, type, operator, registration, route, and live telemetry; pin one to keep tracking it |
| 🖥️ | **[[Screens and Gestures]]** — swipe between the radar, a sortable list, and a stats screen; tap to inspect |
| 🚨 | **[[Alerts and Watchlist]]** — on-screen emergency squawk alerts, plus a tail-number watchlist that pings your phone via ntfy when a chosen aircraft flies over |
| 🕑 | **[[Clock and Brightness]]** — NTP-synced clock and automatic day/night dimming based on your local sunrise and sunset |
| ⚙️ | **[[Configuration Reference]]** — every setting, accessible from any browser on your network |
| ⬆️ | **[[Firmware Updates]]** — devices update themselves over the air from GitHub Releases |
| 🌐 | **[[Network and Setup]]** — first-boot WiFi setup, per-device naming, multi-device support, and OpenSky accounts |
| 🛰️ | **[[Flight Data and Updates]]** — where the data comes from, how often the radar refreshes, and how aircraft positions are predicted between updates |
| 🛒 | **[[Choosing an ADS-B Receiver]]** — shopping guide for running your own local receiver: which dongle, antenna, and software to buy |

- **📟 [[Missileer]]** — the HFGCS / Emergency Action Message console. Its screens, the command‑post watch, alerts, and config are all on its own page.

## Earlier Editions

These pages are for people who already own one. They are no longer offered.

- **🛰️ [[Orbitscope]]** — live space data. The ISS tracker, launch countdown, aurora gauge, alerts, and config are on its own page.
- **🌐 [[Quakescope]]** — the USGS earthquake radar. Its Radar / List / Stats screens, detail card, alerts, and config are on its own page.
- **🐦 [[Quillscope]]** — eBird notable sightings. Its hybrid radar + rotating screens, detail card, alerts, and config are on its own page.
- **🎣 [[Reelscope]]** — the solunar fishing companion for fresh and salt water. Its bite dial, tide / river‑flow / water‑temperature / weather screens, alerts, and config are on its own page.
- **🤖 [[Claudescope]]** — a live gauge for your Claude usage limits (session + weekly), fed by a small sidecar on your network. Its screens, the sidecar setup, alerts, and config are on its own page.
- **🚗 [[Speedscope]]** — a desk speed‑radar that pairs with a MiniSpeedCam on your network. Its Last/Live/Recent/Today/Camera screens, alerts, and config are on its own page.

They all reuse the same Wi‑Fi setup, web config, alerts, and over‑the‑air updates documented in the reference pages.

## New here?

1. **[[Network and Setup]]** — get your Valar Scope onto WiFi and pointed at your location.
2. **[[Configuration Reference]]** — tune the display and data options to taste.
3. Browse the feature pages above to discover everything Blipscope can do.

## Get a Valar Scope

The easiest way to build one is a kit, which includes the display module and the redesigned enclosure parts in one box.

### 👉 [Order a Valar Scopes kit from Valar Systems](https://valarsystems.com/products/blipscope-diy-kit)

Assembly instructions live on the **[[Assembly]]** page.

---

Valar Scopes is built on the original [Micro Radar](https://github.com/AnthonySturdy/micro-radar) project by [Anthony Sturdy](https://github.com/AnthonySturdy), and is maintained by [Valar Systems](https://valarsystems.com).
