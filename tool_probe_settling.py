# Discards the first probe sample on every [tool_probe Tn]
# (klipper-toolchanger-easy). Patches each tool probe's sampling session
# at klippy:connect, so the toolchanger files are never modified.
#
# Copyright (C) 2026
# This file may be distributed under the terms of the GNU GPLv3 license.

class ToolProbeSettling:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.enabled = config.getboolean('enabled', True)
        self.printer.register_event_handler("klippy:connect", self._patch)

    def _patch(self):
        if not self.enabled:
            return
        for name, obj in self.printer.lookup_objects('tool_probe'):
            session = getattr(obj, 'probe_session', None)
            if session is None or not hasattr(session, '_probe'):
                raise self.printer.config_error(
                    "tool_probe_settling: %s has no compatible probe session"
                    % (name,))
            self._wrap(session)

    def _wrap(self, session):
        orig = session.run_probe
        def run_probe(gcmd):
            # Homing (G28) also runs through run_probe; skip there
            if gcmd.get_command() == "G28":
                return orig(gcmd)
            toolhead = self.printer.lookup_object('toolhead')
            probexy = toolhead.get_position()[:2]
            params = session.param_helper.get_probe_params(gcmd)
            epos = session._probe(gcmd)  # throwaway settling sample
            self.printer.lookup_object('gcode').respond_info(
                "settling sample above was dropped (z=%.6f)" % (epos.bed_z,))
            cur_z = toolhead.get_position()[2]
            toolhead.manual_move(
                probexy + [cur_z + params['sample_retract_dist']],
                params['lift_speed'])
            orig(gcmd)
        session.run_probe = run_probe

def load_config(config):
    return ToolProbeSettling(config)
