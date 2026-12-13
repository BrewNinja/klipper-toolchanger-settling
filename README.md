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

- Adds one extra probe per probing point (QGL, mesh, PROBE). The console shows "settling sample above was dropped" after the dropped probe line. It is skipped during G28 homing.
- Relies on `probe_session` (klipper-toolchanger-easy) and `_probe`
  (Klipper's `SampleAveragingHelper`). If an update renames either, Klipper
  refuses to start with "no compatible probe session" naming the tool.
- Untested. Check with `PROBE_ACCURACY SAMPLES=10` on a loaded tool.

## Uninstall

On the printer, over SSH:

    rm ~/klipper/klippy/extras/tool_probe_settling.py
    sed -i '/tool_probe_settling.py/d' ~/klipper/.git/info/exclude
    rm -rf ~/klipper-toolchanger-settling

Then:

1. Delete the `[tool_probe_settling]` line from printer.cfg. Do this at the
   same time as the removal above: Klipper will not start if the section
   remains after the module is gone.
2. If you added it to moonraker.conf, delete the
   `[update_manager klipper-toolchanger-settling]` block, then run
   `sudo systemctl restart moonraker`.
3. Run `FIRMWARE_RESTART`.

To turn it off without uninstalling, put `enabled: False` under
`[tool_probe_settling]` and restart.
