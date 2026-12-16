# Changelog

Each release has a `## <version>` heading matching `manifest.json` and the
`v<version>` git tag. `scripts/release.sh` and the release workflow read the
section under that heading as the GitHub release notes.

## 0.2.3

- Security: a small keymap YAML file can no longer make the bridge allocate
  unbounded memory (marketplace review finding on #13889).
  - `ortho_layout` checks its key count against the 256-key limit before
    building any geometry and rejects larger layouts with `too_many_keys`;
    negative `thumbs` are rejected.
  - Layer rows are capped at 256 keys while they are flattened, so YAML
    aliases that repeat a long row cannot expand a layer past the limit.
  - Key legends are read only from scalar values, so aliases nested into a
    legend are not expanded into text.

## 0.2.2

- Fix unreadable panel text when the Omarchy bar is transparent. The panel
  took its text color from the bar's wallpaper-adaptive foreground, which
  turns dark over a light wallpaper while the panel keeps its dark surface.
  Panel content now uses the theme foreground, as Omarchy's built-in panels
  do; the bar icon still follows the wallpaper.

## 0.2.1

- The panel header uses the same split-keyboard icon as the bar instead of
  the generic keyboard glyph. Preview screenshot updated to match.

## 0.2.0

- The bar widget is now a single split-keyboard icon, dimmed while the
  keyboard is disconnected. Battery and layer moved out of the bar and its
  tooltip, where they kept changing while you typed; they stay in the panel.
- The panel's layer tabs follow the keyboard: switching layers selects that
  layer's tab while the panel is open, not only when it opens.
- New preview screenshot; the README demo GIF is gone.

## 0.1.2

- Fix the bar widget rendering a few pixels tall on Omarchy 4.5, which
  scales a bar button's custom icon down to a single icon's size. The
  widget now draws its battery and layer text as the button's own content.

## 0.1.1

- `scripts/release.sh` checks `main` and the release tag with
  `git ls-remote` instead of fetching, so the Omarchy marketplace security
  baseline no longer flags it. No change to the plugin itself.

## 0.1.0

First release.

- Bar widget showing each half's battery and the active layer name, with
  low-battery colors and a greyed-out right half while it is disconnected.
- Click panel with per-half battery and trend, BLE profile, right-half link,
  firmware revision, caps word state when the firmware reports it, and one tab
  per keymap layer drawn from a keymap-drawer YAML file.
- Desktop notifications at 20%, 10% and 5% per half, and when the right half
  stays disconnected for over a minute.
- Reads the custom ZMK status GATT service when the firmware has it and falls
  back to the standard Battery Service otherwise.
- Resolves keymap-drawer `mdi:` legends, and common `material:` names, to
  Nerd Font icons.
