# klipper-toolchanger-settling

Discards the first probe sample on every `[tool_probe Tn]` in
klipper-toolchanger-easy. It patches the tools' probe sessions when Klipper
connects, so no toolchanger files are modified and toolchanger updates
cannot overwrite it.

## Install (on the printer)

    cd ~
    git clone https://github.com/BrewNinja/klipper-toolchanger-settling.git
    bash ~/klipper-toolchanger-settling/install.sh

Add to printer.cfg:

    [tool_probe_settling]

Optional: `enabled: False` turns it off without removing the section.

Add the block from `moonraker_update_manager.conf` to moonraker.conf for
automatic updates, then restart Moonraker and Klipper.

## Notes

- Adds one extra probe per probing point.
- Relies on `probe_session` (klipper-toolchanger-easy) and `_probe`
  (Klipper's `SampleAveragingHelper`). If an update renames either, Klipper
  refuses to start with "no compatible probe session" naming the tool.
- Untested. Check with `PROBE_ACCURACY SAMPLES=10` on a loaded tool.
