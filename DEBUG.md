# Debugging DuckStreams

These steps apply to **any compatible Aniyomi-format host** — Aniyomi-format apps, Aniiku, Animiru, AnymeX/DuckX and other extensions-lib 16 forks. Menu names, log tags and player controls may differ by app.

DuckStreams does not print manifest URLs, API keys or TorBox tokens. Do not add logging that exposes them, and never paste a playback manifest URL into a bug report, screenshot or chat. A manifest URL can contain your TorBox API key or private add-on configuration.

## 1. Capture useful diagnostics

1. Open **DuckStreams settings** and enable **Show stream diagnostics**.
2. Reproduce the problem.
3. Note the on-screen error, then turn diagnostics off again when you are done.

With diagnostics enabled, DuckStreams logs how it resolved the title, episode and streams (`media-resolve`, `episode-map`, `stream-map`), subtitle decisions and filtering, and appends episode IDs to source labels. You can also run **Test manifests** to check whether your stream, metadata and OpenSubtitles manifests loaded and which resources they advertise.

For deeper logs, connect the device with ADB and capture logcat:

```bash
adb logcat -c
adb logcat > duckstreams-logcat.txt
```

On **AnymeX/DuckX**, this narrower capture is usually enough:

```bash
adb logcat -s AnymeX_Hoster RuntimeBridge AndroidRuntime
```

Other hosts use different log tags or process names. If you are unsure, capture everything and filter the file afterwards.

Before sharing a log, search it for `manifest`, `token`, `torbox`, add-on hostnames, playback URLs and any other private values, then remove or redact those lines. Never share a full manifest URL or its query string.

## 2. Check the common cases

### Repository does not appear

- The repository URL must be the raw `index.min.json` URL, not a GitHub page URL or an APK link:
  `https://raw.githubusercontent.com/kusokohei/Duckstreams-Extension/repo/index.min.json`
- The URL must use the `repo` branch. Open it in a browser first; it must return a JSON array beginning with `[`.
- Every compatible host adds repositories in its own settings; look for **Extensions → Repositories** or the equivalent menu in your app.
- If you maintain the repository, run **Actions → Release DuckStreams**, enable publishing from `main`, and check that both the build and publish jobs are green.

### Search, posters or details are missing

- Leave **Metadata manifest URL** blank (or at its default) to use built-in AIOMetadata.
- If you entered a custom metadata provider, its URL must be an HTTPS `manifest.json` and it must supply the catalogues, metadata and `videos` DuckStreams needs for movies and series.
- If built-in AIOMetadata is unreachable, DuckStreams can fall back to Cinemeta for up to 60 seconds and then retry AIOMetadata. A custom metadata URL never falls back silently.
- Try a plain title such as `Inception` or `The Mentalist`; punctuation-heavy searches can return fewer results.
- Confirm the device can reach both your playback add-on and the selected metadata provider.
- Confirm the host actually installed DuckStreams as an extensions-lib 16 extension; an app without extensions-lib 16 (`AniSource`) support cannot run this build.

### Seasons or episodes are missing

- Confirm the selected metadata provider returns `videos` for the series. Metadata completeness is limited by what the provider supplies.
- Anime lists normally stay one continuous numbered episode list; live-action TV keeps season grouping.
- Season 0 entries are preserved and shown as **Specials** when the provider supplies them and the host displays season groups.
- Enable **Show anime specials** to append season-0 OVAs/specials after regular anime episodes.
- On **AnymeX/DuckX**, try **Seasons Anymex hack** if seasons are not appearing; other hosts that already expose season lists should not need it.
- Per-episode thumbnails, descriptions, air dates and filler markers are supplied by the extension, but the host decides whether and how to display them.
- With diagnostics enabled, look for `media-resolve`, `episode-map` and `stream-map` lines. They show the canonical media ID/type, requested season/episode/absolute coordinates, and whether streams were kept or dropped.

### No streams, or playback does not start

- Enter your playback manifest URL under **Duck Streams manifest URL** and tap **Test manifests**.
- The **first** configured manifest line supplies video streams; additional lines are checked for subtitle resources only. DuckStreams does not merge streams across manifests.
- Confirm that add-on's manifest advertises the `stream` resource for the requested type (`movie` or `series`) and returns results for the title and episode.
- Check the add-on directly with its `/stream/...` endpoint only if you can do so without exposing credentials.
- DuckStreams maps both **direct HTTP(S)/debrid** links and **torrent/infoHash/magnet** results. Direct HTTP(S) playback needs a host player that can open the URL. Torrent sources need a host with Torrent/TorrServer playback (for example AnymeX/DuckX with TorrServer configured). DuckStreams does not bundle TorrServer or a debrid account.
- If your host supports torrents but nothing appears, keep **Show HTTP streams** on if you also want debrid/HTTP results, set **Minimum stream resolution** to **Any resolution**, or enable **Show unverified torrents** to include unconfirmed files or season packs. Streams that explicitly name a different episode are still rejected.
- If no matching source remains, DuckStreams fails explicitly with the requested episode identity rather than playing a different episode. Choose another source or add a better-matching add-on result.

### Subtitles are missing

- Subtitles come from the release itself when supplied, then configured add-ons advertising the Stremio `subtitles` resource, then the metadata manifest, then OpenSubtitles v3 when **OpenSubtitles v3 fallback** is enabled.
- Built-in OpenSubtitles v3 needs a resolvable IMDb ID from the metadata provider.
- Keep **Release-specific subtitle requests** on to send filename, video hash and size for closer matches.
- Check the player's subtitle track selector: the host or player controls how tracks are loaded and displayed.
- Sidecar `.srt`/`.ass` files packed inside a torrent may not be surfaced if the host or TorrServer filters the file list to video; embedded MKV subtitles normally come from the player's **Embedded** tab, not the extension.

### A manifest URL is rejected

- Each manifest URL must be `https://.../manifest.json` or `stremio://.../manifest.json`.
- `http://` is not accepted for add-on manifest URLs. (This does not restrict individual playback stream URLs returned by the add-on.)
- Remove spaces, quotes and line wrapping around the pasted URL. If you enter multiple lines, put one manifest URL per line.
- The metadata manifest accepts `https://.../manifest.json` only.

## 3. Report a problem without leaking secrets

Include:

- Host app name and version (for example Aniiku, Animiru, AnymeX/DuckX or another fork), plus device and Android version.
- DuckStreams extension version shown in the host (current release: `16.45`).
- Title, media type (movie or series), season and episode where relevant.
- The exact on-screen error.
- Whether you are using built-in AIOMetadata or a custom metadata provider.
- Whether the host supports Torrent/TorrServer playback if the problem involves torrent sources.
- Relevant diagnostics/log lines **after redacting manifest URLs, tokens, add-on hostnames, playback links and other private data**.

Do **not** include:

- The playback manifest URL or any part of its query string.
- TorBox or debrid API keys, add-on configuration URLs or private playback links.
- Your keystore, signing keys or GitHub Actions secrets.
- An unredacted log file or screenshot showing any of the above.

## 4. Current scope and host-dependent behavior

- **Metadata and episodes:** Catalogues, search, title details, seasons, episode data, thumbnails, descriptions, air dates and IMDb ratings come from AIOMetadata by default or from your chosen metadata manifest. Completeness depends on that provider.
- **Streams:** The first configured stream manifest supplies video streams; extra manifest lines are used for subtitles only. Direct HTTP(S)/debrid sources and torrent/infoHash/magnet results are mapped, but playback depends on what your host and player support.
- **Subtitles:** Tracks are collected from the release, configured subtitle add-ons, the metadata manifest and OpenSubtitles v3. Sidecar files inside torrents and embedded MKV tracks depend on the host's torrent engine and player.
- **Host UI:** The extension supplies data; the host draws the source list, episode cards, season selector, player filters and title-rating badge. Appearance and availability of those UI features vary between compatible forks.
- **Extension API:** DuckStreams targets extensions-lib 16 (`AniSource`). The host must support that API; older or non-lib16 extensions runtimes are not supported.

For the full feature and settings reference, see the [main README](README.md) and the [DuckStreams module README](src/all/duckstreams/README.md).
