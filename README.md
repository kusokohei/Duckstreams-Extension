<div align="center">

<img src="src/all/duckstreams/res/mipmap-xxxhdpi/ic_launcher.png" alt="DuckStreams icon" width="144" height="144">

<h1 align="center">DuckStreams</h1>

<p><strong>Stremio-powered streams, rich episode data and subtitles for every compatible Aniyomi-format app.</strong></p>

<p><sub>Built for Aniyomi, Aniiku, Animiru, AnymeX/DuckX and other extensions-lib 16 forks — not just AnymeX.</sub></p>

<a href="#compatibility"><img src="https://img.shields.io/badge/Compatibility-Aniyomi%20%E2%80%A2%20Aniiku%20%E2%80%A2%20Animiru%20%E2%80%A2%20AnymeX%20%2F%20DuckX-7B6CF6?style=for-the-badge" alt="Compatible with Aniyomi, Aniiku, Animiru, AnymeX and DuckX"></a>
<a href="https://github.com/kusokohei/Duckstreams-Extension/releases"><img src="https://img.shields.io/badge/Extension-16.45-4FB7E8?style=for-the-badge" alt="Extension version 16.45"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-F59E6C?style=for-the-badge" alt="Apache License 2.0"></a>

<br><br>

<a href="#preview"><img src="https://img.shields.io/badge/PREVIEW-E8B86D?style=for-the-badge" alt="Preview"></a>
<a href="#install"><img src="https://img.shields.io/badge/INSTALL-7B6CF6?style=for-the-badge" alt="Install"></a>
<a href="#compatibility"><img src="https://img.shields.io/badge/COMPATIBILITY-4FB7E8?style=for-the-badge" alt="Compatibility"></a>
<a href="#settings"><img src="https://img.shields.io/badge/SETTINGS-F59E6C?style=for-the-badge" alt="Settings"></a>
<a href="#episodes-and-specials"><img src="https://img.shields.io/badge/EPISODES-9B8AFB?style=for-the-badge" alt="Episodes"></a>
<a href="#troubleshooting"><img src="https://img.shields.io/badge/HELP-5BBFA3?style=for-the-badge" alt="Troubleshooting"></a>

</div>

> [!IMPORTANT]
> **DuckStreams is not AnymeX-only.** It is an Aniyomi-format extension built on **extensions-lib 16 (`AniSource`)**. Use it in **Aniyomi, Aniiku, Animiru, AnymeX/DuckX** and other Aniyomi-format forks that support the extensions-lib 16 API.

DuckStreams connects your anime app to **your own** Stremio-protocol playback add-on configured for **Duck Streams / AIOStreams** (for example with TorBox), while using **AIOMetadata** for catalogues, title details, seasons, episodes and ratings by default.

> [!NOTE]
> DuckStreams is a client-side extension — **not a media host, scraper or streaming service**. You bring your own compatible playback add-on. This project does not include, host or distribute video content.

---

## Preview

<div align="center">

<a href="docs/screenshots/preview-sheet.png"><img src="docs/screenshots/preview-sheet.png" alt="DuckStreams UI concept preview: Season 1 episode cards, the Season 1 / Season 2 / Specials menu, Specials episodes, and the stream server picker for Episode 1" width="100%"></a>

<br><br>

<strong>Tap any screen below to open the full-resolution capture</strong>

</div>

<br>

<table>
  <tr>
    <td align="center" width="25%">
      <a href="docs/screenshots/01-season-1-episodes.png"><img src="docs/screenshots/01-season-1-episodes.png" alt="DuckStreams details page with the Season 1 episode list" width="100%"></a>
      <br><br>
      <strong>📺 Details &amp; Episodes</strong><br>
      <sub>Source card, per-episode thumbnails, air dates and descriptions.</sub>
    </td>
    <td align="center" width="25%">
      <a href="docs/screenshots/02-season-selector.png"><img src="docs/screenshots/02-season-selector.png" alt="DuckStreams season selector with Season 1, Season 2 and Specials" width="100%"></a>
      <br><br>
      <strong>🎞️ Season Selector</strong><br>
      <sub>Season 1, Season 2 and <strong>Specials</strong> in one menu.</sub>
    </td>
    <td align="center" width="25%">
      <a href="docs/screenshots/03-specials-episodes.png"><img src="docs/screenshots/03-specials-episodes.png" alt="DuckStreams Specials episode list" width="100%"></a>
      <br><br>
      <strong>✨ Specials</strong><br>
      <sub>Season 0 episodes with their own count, thumbnails and dates.</sub>
    </td>
    <td align="center" width="25%">
      <a href="docs/screenshots/04-stream-servers.png"><img src="docs/screenshots/04-stream-servers.png" alt="DuckStreams stream server picker sheet for Episode 1" width="100%"></a>
      <br><br>
      <strong>▶️ Stream Pickers</strong><br>
      <sub>Server sheet with a <strong>Remember Server</strong> option and stream details.</sub>
    </td>
  </tr>
</table>

> [!NOTE]
> This is a **UI concept preview** of the DuckStreams watch flow in a DuckX/AnymeX-style layout. The data shown comes from DuckStreams; the real look and available controls depend on your host, so they may differ in Aniiku, Animiru, AnymeX/DuckX and other compatible forks. Select the preview sheet or any screen card to open the full-size image.

---

## Compatibility

One extension package for the whole Aniyomi-format ecosystem:

| Host | Works with DuckStreams? | Notes |
| --- | :---: | --- |
| **Aniyomi and Aniyomi-format apps** | ✅ | Requires a host/runtime that implements **extensions-lib 16 (`AniSource`)**. |
| **Aniiku** | ✅ | Supported through the same extensions-lib 16 extension package. |
| **Animiru** | ✅ | Supported through the same extensions-lib 16 extension package. |
| **AnymeX / DuckX** | ✅ | All DuckStreams features used there, including the season selector, episode metadata and TorrServer playback (host version permitting). |
| **Other forks** | ✅ | Works if the fork can install Aniyomi-format repositories and load extensions-lib 16 extensions, and can play the stream type you choose. |

> [!TIP]
> **The extension provides the data; your host draws the UI.** Season selectors, per-episode thumbnails and descriptions, player filters and title-rating badges may look or behave differently from fork to fork. Torrent playback needs a host with Torrent/TorrServer support.

---

## Install

The same repository works in every compatible host.

### 1. Add the DuckStreams repository

Copy this raw repository index URL:

```text
https://raw.githubusercontent.com/kusokohei/Duckstreams-Extension/repo/index.min.json
```

1. Open your app's **Settings → Extensions → Repositories** (menu wording varies by fork).
2. Choose **Add repository** and paste the URL above.
3. Open the added repository and install **DuckStreams**.
4. Open **DuckStreams** in Installed extensions to enter your playback manifest.

> [!WARNING]
> Use the **raw `index.min.json` URL on the `repo` branch** — not a GitHub page, an APK link or a Stremio manifest URL.

Updates arrive through the same repository whenever a new extension build is published.

### 2. Know your three URLs

These URLs do different jobs — do not interchange them:

| URL | What it does | Where it goes |
| --- | --- | --- |
| **DuckStreams repository index** | Lets your app find and update DuckStreams | Your host's repository settings |
| **Your Duck Streams / AIOStreams manifest** | Supplies the streams configured in your add-on | DuckStreams' **Duck Streams manifest URL** setting |
| **AIOMetadata manifest** | Supplies catalogues, search, title details, episodes and ratings | Built in by default; only enter one under **Metadata manifest URL** if you want a custom provider |

### 3. Configure playback

1. Configure your **Duck Streams / AIOStreams** add-on with the playback sources you want (TorBox or another debrid service may be required for cached torrents).
2. Copy its `manifest.json` URL.
3. Paste it into **Duck Streams manifest URL** and save.
4. Leave **Metadata manifest URL** blank to use built-in AIOMetadata, or enter a different HTTPS Stremio metadata manifest if it supports the catalogues and metadata DuckStreams needs.
5. Set your preferred languages, then tap **Test manifests** to check your add-ons.

> [!CAUTION]
> Your playback manifest URL can contain your TorBox token, API key or private add-on configuration. **Treat it like a password.** Never post it in issues, screenshots, chats or logs.

Built-in AIOMetadata default:

```text
https://aiometadata.elfhosted.com/stremio/fd14ca8b-cb32-40ec-9752-35a2c561f51c/manifest.json
```

If the built-in AIOMetadata provider is temporarily unreachable, DuckStreams can fall back to Cinemeta for up to 60 seconds and then retry AIOMetadata. A custom metadata manifest URL never falls back silently.

---

## Features

| | |
| --- | --- |
| **🔎 Stremio catalogue search** | Searches every catalogue advertising Stremio `search` in parallel, ranks exact title matches first and supports paging. Filter by Type, Genre, Year and Catalog. |
| **📚 Popular and Latest** | Aggregates media catalogues with stable paging and round-robin interleaving. Latest prefers catalogues advertising recently updated entries. |
| **🎬 Rich anime details** | Title details, provider metadata and ratings in the description, with deterministic season and episode data. |
| **📺 Seasons and Specials** | Anime stays one continuous numbered episode list; live-action TV keeps season grouping. Provider-supplied season 0 entries are labelled **Specials** when your host supports them. |
| **🖼️ Episode-first metadata** | Per-episode thumbnails, descriptions with runtime/filler/recap tags, air dates and filler markers, kept in provider order. |
| **🧲 Flexible source types** | Direct HTTP(S)/debrid streams and torrent/infoHash/magnet sources, with resolution, size, bitrate, format, release group or indexer, language hints and subtitle availability. |
| **💬 Smart subtitles** | Pulls subtitles from the release, configured subtitle add-ons, the metadata manifest and OpenSubtitles v3, with language priority and duplicate cleanup. |
| **⚡ Cached for speed** | Short-lived TTL caches for manifests, metadata, catalogues, streams and subtitles make repeat visits and season switches much faster. |
| **🛠️ Built-in diagnostics** | Test your manifests and enable stream diagnostics when you need to see how media, episodes and streams were resolved. |

---

## Settings

| Setting | Default | What it controls |
| --- | --- | --- |
| **Duck Streams manifest URL** | Not configured | One URL per line. The **first** supplies video streams; **all** lines are checked for subtitle add-ons. Both `https://.../manifest.json` and `stremio://.../manifest.json` are accepted. |
| **Metadata manifest URL** | Built-in AIOMetadata | Catalogues, search, title details, seasons, episodes and IMDb ratings. Leave blank or keep the default for AIOMetadata; a custom URL must be an HTTPS `manifest.json`. |
| **Preferred language** | `en` | Prioritises matching streams and subtitle tracks. Use codes such as `en`, `ja` or `pt-BR`. Leave blank to disable prioritisation. |
| **Preferred subtitle language** | Same as stream language | Optional comma-separated priority list, for example `en, ja, pt-BR`. Earlier languages come first. Leave blank to reuse the stream language. |
| **Stream title style** | Minimal (iOS-style) | Quiet two-line labels with monochrome glyphs, or **Emoji** for colour badges. |
| **Minimum stream resolution** | Any resolution | Hide streams below **720p**, below **1080p**, or show **2160p only**. Streams without a recognisable resolution stay visible. |
| **Show HTTP streams** | On | Include direct HTTP/debrid streams alongside torrents. Turn off for torrent/P2P only. |
| **Show unverified torrents** | Off | Include torrents whose filename does not confirm the selected episode, or season packs. These get an **Unverified** marker. Streams that explicitly name a different episode are still rejected. |
| **Show anime specials** | Off | Append season-0 OVAs/specials after regular anime episodes, keeping their own season-0 playback coordinates. |
| **OpenSubtitles v3 fallback** | On | Query the built-in OpenSubtitles v3 add-on in addition to your configured add-ons. |
| **Release-specific subtitle requests** | On | Send the release filename, video hash and size to subtitle add-ons for closer matches, while keeping a shared fallback request. |
| **Show stream diagnostics** | Off | Logs how media, episodes, streams and subtitles were resolved and adds episode IDs to source labels. |
| **Seasons Anymex hack** | Off | Optional compatibility toggle for AnymeX/DuckX season grouping. Leave off unless seasons are not appearing for you on that host. |
| **Test manifests** | — | Fetches every configured stream manifest, the metadata manifest and OpenSubtitles, then reports which loaded, their add-on names and supported resources, or the error. |

> [!IMPORTANT]
> Changing any setting clears the session caches immediately, so the new value applies without restarting your app.

---

## Episodes and Specials

<p align="center">
  <code>Search</code> → <code>Details</code> → <code>Seasons / Specials</code> → <code>Episodes</code> → <code>Sources</code> → <code>Play</code>
</p>

DuckStreams treats the metadata provider and episode coordinates as the source of truth:

- **Anime episode lists** stay one continuous numbered list, even when metadata is split across seasons.
- **Live-action TV** keeps its normal season grouping.
- **Season 0** entries are preserved and displayed as **Specials** when supplied by the provider and rendered by the host.
- **Per-episode data** includes the provider thumbnail, overview plus runtime/filler/recap tags, release date and filler flag.
- **Clean episode lists** merge duplicates, keep scheduled episodes that have real details, and skip empty unreleased placeholders.
- **Accurate episode matching** understands names such as `S02E01`, `2x01`, `Season 2 Episode 1` and absolute anime numbering, including single files inside season packs.
- **No wrong-episode playback**: streams that explicitly name another episode are rejected, and playback fails with a clear mismatch instead of playing the wrong thing.

These fields are supplied to the host; how prominently they appear depends on the host app's UI.

---

## Playback and subtitles

### Streams

- The **first** configured manifest supplies streams. Extra manifest lines are used for subtitle resources, not stream merging.
- Direct **HTTP(S)/debrid** links and **torrent/infoHash/magnet** results are mapped into playable sources. Torrent sources need a host with Torrent/TorrServer playback.
- Source labels keep only useful details: resolution, size, bitrate, format, HTTP/torrent type, release group or indexer, compact language hints and subtitle availability.
- Duplicate sources are grouped and the most complete candidate is kept.
- Minimum resolution, HTTP visibility and unverified torrents are controlled in DuckStreams settings; additional player filters and the rating badge are controlled by your host app.

### Subtitles

Subtitles are collected in this order:

<p align="center">
  <code>Release-attached subtitles</code> → <code>Configured subtitle add-ons</code> → <code>Metadata manifest</code> → <code>OpenSubtitles v3</code>
</p>

- Release-specific subtitle requests send the filename, video hash and size when available for closer matches.
- Duplicate tracks for regional or case variants such as `en`, `eng`, `en-US` and `English` are collapsed.
- Preferred-language tracks are listed first in your priority order, and forced/SDH flags are shown when the add-on supplies them.
- Source labels show a compact subtitle hint, for example `3 subs · EN/JA`.

> [!NOTE]
> Some subtitle sources are controlled by the host or player. Sidecar `.srt`/`.ass` files packed inside a torrent may not appear if the host's torrent engine filters file lists to video files, and embedded MKV subtitles are normally found in the player's **Embedded** tab rather than the extension.

---

## Troubleshooting

| Problem | Try this |
| --- | --- |
| **Repository does not appear** | Make sure this is the raw `repo` branch `index.min.json` URL and that it returns a JSON array starting with `[`. |
| **No streams / “not configured”** | Enter your Duck Streams / AIOStreams `manifest.json` URL under **Duck Streams manifest URL**, then run **Test manifests**. The first manifest must advertise and return the `stream` resource for the requested movie or series. |
| **Search, posters or details missing** | Leave metadata blank to use AIOMetadata, or check that your custom HTTPS metadata manifest returns catalogues, metadata and `videos` for the title. |
| **Episodes or Specials missing** | Confirm the metadata provider returns episode data for the series. Enable **Show anime specials** for season-0 OVAs, and on AnymeX/DuckX try **Seasons Anymex hack** if season grouping is missing. |
| **Source list is empty or too short** | Keep **Show HTTP streams** on, set **Minimum stream resolution** to **Any resolution**, or enable **Show unverified torrents** for unconfirmed season packs. Also check that your host supports torrent playback if you only want torrents. |
| **Subtitles missing** | Keep **OpenSubtitles v3 fallback** and **Release-specific subtitle requests** on, confirm the provider supplies an IMDb ID, and check the player's subtitle track selector. |
| **Playback error about a mismatch** | DuckStreams refused a source that did not match the requested episode. Choose another source, or enable **Show unverified torrents** only if you accept unconfirmed candidates. |

For deeper diagnostics, enable **Show stream diagnostics** and look for the `media-resolve`, `episode-map` and `stream-map` log events. Before sharing any log, remove manifest URLs, tokens, hostnames, playback links and other private data.

---

## Privacy and security

- This repository does **not** contain your personal playback manifest, TorBox token, API key or signing credentials.
- Playback requests go only to the add-on you configure. Catalogue and metadata requests go to AIOMetadata by default, or to the metadata provider you choose.
- OpenSubtitles v3 is queried for subtitles when the fallback is enabled.
- **Never share** complete manifest URLs, access tokens, playback links, keystores, GitHub Actions secrets or unredacted logs in issues, screenshots or discussions.

---

## Development and releases

- **Current extension build:** `16.45` — extensions-lib `16`, version code `45`.
- **Product release:** `v1.0`; the extension build version and the release tag are separate.
- **Technical documentation:** [DuckStreams module README](src/all/duckstreams/README.md) covers catalogues, caching, episode mapping, stream filtering, subtitles and tests in detail.

Maintainers can run **Actions → Release DuckStreams → Run workflow**:

- Pushes and manual runs with publishing unchecked build and upload the `duckstreams-release` artifact.
- Publishing is opt-in and only allowed from `main`: it updates the `repo` branch index/APK and replaces the APK on the existing `v1.0` release without moving its tag or editing its notes.
- Signed builds require the configured Android SDK and the repository's `ALIAS`, `KEY_STORE_PASSWORD`, `KEY_PASSWORD` and `SIGNING_KEY` secrets. Never commit a keystore, `local.properties` or credentials.

Module-scoped checks:

```bash
./gradlew :src:all:duckstreams:spotlessCheck
./gradlew :src:all:duckstreams:testDebugUnitTest
./gradlew :src:all:duckstreams:assembleRelease
```

---

## Credits and license

DuckStreams is an independent extension that does not include or host media. It exists thanks to:

- **Kusokohei (me)** — I built and maintain DuckStreams.
- **Akariusedyeet / dawn-used-yeet-alt** — season support (PR #70) and additional contributions.
- **[Yūzōnō anime-extensions](https://github.com/yuzono/anime-extensions)** — this repository is a fork of it; it supplies the build logic, `core`, `extensions-lib`, shared libraries and repository tooling.
- **[Keiyoushi](https://github.com/keiyoushi/extensions-source) / [Yūzōnō manga extensions](https://github.com/yuzono/tachiyomi-extensions)** and **[Secozzi/aniyomi-extensions](https://github.com/Secozzi/aniyomi-extensions)** — upstream extension framework, conventions and scripts that this repo's tooling derives from.
- **[Aniyomi](https://github.com/aniyomiorg/aniyomi), Aniiku, [Animiru](https://github.com/Animiru), AnymeX/DuckX** and other compatible host developers — the extensions-lib 16 runtime and app UI.
- **Stremio add-on ecosystem** — the Stremio add-on protocol, **AIOMetadata**, **OpenSubtitles v3**, and **Duck Streams / AIOStreams**.

Licensed under the [Apache License 2.0](LICENSE).

<div align="center">

<a href="https://github.com/kusokohei/Duckstreams-Extension"><img src="https://img.shields.io/badge/Star-DuckStreams-F59E6C?style=for-the-badge&logo=github&logoColor=white" alt="Star DuckStreams on GitHub"></a>

<br><br>

<sub>Made for the whole Aniyomi-format ecosystem — Aniyomi, Aniiku, Animiru, AnymeX/DuckX and every compatible fork.</sub>

</div>
