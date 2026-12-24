# DuckStreams v1.0

**DuckStreams 16.45** is the latest Aniyomi-format extension build for **Duck Streams / AIOStreams** playback with **AIOMetadata** catalogue and title information. It is built for **compatible extensions-lib 16 hosts** — including Aniyomi-format apps, **Aniiku**, **Animiru**, **AnymeX/DuckX** and other compatible forks — not just AnymeX.

The product release tag remains **v1.0**. The published APK and repository index report extension version **16.45** (extensions-lib 16, version code 45).

## 🌟 Features

- **Broad host compatibility:** One Aniyomi-format package for Aniyomi-format apps, Aniiku, Animiru, AnymeX/DuckX and other extensions-lib 16 (`AniSource`) hosts.
- **AIOMetadata by default:** Catalogues, search, title details, seasons, episodes and IMDb ratings use AIOMetadata by default. If the built-in provider is temporarily unreachable, DuckStreams can fall back to Cinemeta for up to 60 seconds and then retry AIOMetadata; a custom metadata manifest never falls back silently.
- **Stremio catalogue search:** Searches every catalogue advertising the Stremio `search` resource in parallel, ranks title matches, supports paging and exposes `Type`, `Genre`, `Year` and `Catalog` filters. Popular and Latest aggregate media catalogues with stable paging.
- **Seasons, Specials and episode metadata:** Anime keeps a continuous numbered episode list while live-action TV keeps season grouping. Provider-supplied season 0 entries are preserved as **Specials** when the host displays season groups. Episodes carry provider thumbnails, overviews with runtime/filler/recap tags, air dates and filler markers.
- **Flexible playback sources:** The first configured manifest supplies video streams; extra manifest lines are checked for subtitle resources only. Direct **HTTP(S)/debrid** streams and **torrent/infoHash/magnet** results are mapped into playable sources. Torrent playback requires a host with Torrent/TorrServer support.
- **Useful source labels and filters:** Stream labels include available resolution, size, bitrate, format, HTTP/torrent type, release group or indexer, language hints and subtitle availability. Settings include minimum stream resolution, HTTP stream visibility and optional unverified torrents.
- **Subtitles:** Collects subtitles from the release, configured subtitle add-ons, the metadata manifest and built-in OpenSubtitles v3 fallback. Supports preferred-language ordering, release filename/hash/size matching, duplicate cleanup and forced/SDH labels.
- **IMDb ratings:** Valid provider-supplied IMDb ratings appear in the extension description; missing or invalid values are omitted.
- **Performance and diagnostics:** Short-lived caches cover manifests, metadata, catalogues, streams and subtitles. **Test manifests** checks configured add-ons, and **Show stream diagnostics** logs media, episode, stream and subtitle resolution.

## 🔧 Bug Fixes & Improvements

- Improves search filtering, result ranking, canonical media identity and movie/series type handling.
- Improves season and episode mapping, ordering, duplicate merging and release-date handling, including `S02E01`, `2x01`, `Season 2 Episode 1` and absolute anime numbering.
- Matches single-episode files inside season packs and rejects streams that explicitly name a different episode.
- Skips empty unreleased placeholder episodes while keeping scheduled episodes that have real release or overview data.
- Preserves season 0 specials even when their descriptive metadata is incomplete; **Show anime specials** can append them after regular episodes with season-0 playback coordinates.
- Carries per-episode thumbnails, summaries, air dates and filler markers into episode metadata and preserves provider ordering for hosts that display them.
- Groups duplicate streams and keeps the most complete candidate; subtitle tracks are deduplicated and preferred-language tracks are ordered first.
- Prevents wrong-episode playback: when no valid source remains, DuckStreams fails explicitly with the requested episode identity.
- Adds more reliable host compatibility wording and settings guidance across the README, module documentation and diagnostics guide.

## 🧹 Chores & Documentation

- Rewrote the main README as a compatibility-first guide for all Aniyomi-format hosts, including install steps, the three different URL types, settings, episodes and Specials, playback, subtitles, troubleshooting, privacy and a UI preview.
- Updated the module README and debugging guide for current HTTP, torrent, subtitle and metadata behavior instead of AnymeX-only or direct-HTTP-only wording.
- Published the `16.45` APK and repository index through the **Release DuckStreams** workflow while keeping the product release tag **v1.0** and replacing the release APK in place.
- Clarifies install, playback and metadata URLs in setup and troubleshooting guidance.

## Compatibility and limits

- Requires a host that implements **extensions-lib 16 (`AniSource`)** and can play the stream type you choose.
- You must provide your own compatible Duck Streams / AIOStreams playback add-on. This project does not include or host media.
- Your playback manifest URL may contain a TorBox token, API key or private add-on configuration; keep it secret and never share it in issues, screenshots or logs.
- The first configured stream manifest supplies video streams; streams are not merged across manifests.
- Host UI controls the season selector, episode cards, player filters and separate title-rating badge. These can look or behave differently between compatible forks.
- Metadata and episode completeness depend on the selected metadata provider.
- Sidecar subtitle files inside torrents and embedded MKV tracks depend on the host's torrent engine and player.

## Verification note

Regression tests cover season/episode mapping, season 0 specials, ratings, stream filtering and subtitle handling. Install and test the signed APK in your host against live metadata and playback add-ons before treating provider-specific behavior as verified; APK signature and structure checks alone do not establish runtime compatibility.
