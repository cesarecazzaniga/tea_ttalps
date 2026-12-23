import re

# Generator-level filter efficiencies for the tt+ALP signal samples, measured separately (dimensionless).
# Keyed by mass point "mAlp-<m>_ctau-<ctau>", independent of the year: the sample path
# (e.g. "signals2017_new/tta_mAlp-0p35GeV_ctau-1e4mm") is reduced to that point for the lookup.
# "uncertainty" is the absolute uncertainty on the efficiency.
# Source/version: <fill in where these numbers come from>

gen_efficiencies = {
    "mAlp-0p35GeV_ctau-1e-5mm": {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-2GeV_ctau-1e-5mm":    {"filter_efficiency": 0.992, "uncertainty": 0.003984},
    "mAlp-7GeV_ctau-1e-5mm":    {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-12GeV_ctau-1e-5mm":   {"filter_efficiency": 0.990, "uncertainty": 0.004450},
    "mAlp-30GeV_ctau-1e-5mm":   {"filter_efficiency": 0.996, "uncertainty": 0.002823},
    "mAlp-60GeV_ctau-1e-5mm":   {"filter_efficiency": 0.998, "uncertainty": 0.001998},

    "mAlp-0p35GeV_ctau-1e-3mm": {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-2GeV_ctau-1e-3mm":    {"filter_efficiency": 0.992, "uncertainty": 0.003984},
    "mAlp-7GeV_ctau-1e-3mm":    {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-12GeV_ctau-1e-3mm":   {"filter_efficiency": 0.990, "uncertainty": 0.004450},
    "mAlp-30GeV_ctau-1e-3mm":   {"filter_efficiency": 0.996, "uncertainty": 0.002823},
    "mAlp-60GeV_ctau-1e-3mm":   {"filter_efficiency": 0.998, "uncertainty": 0.001998},

    "mAlp-0p35GeV_ctau-1e0mm":  {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-2GeV_ctau-1e0mm":     {"filter_efficiency": 0.992, "uncertainty": 0.003984},
    "mAlp-7GeV_ctau-1e0mm":     {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-12GeV_ctau-1e0mm":    {"filter_efficiency": 0.990, "uncertainty": 0.004450},
    "mAlp-30GeV_ctau-1e0mm":    {"filter_efficiency": 0.996, "uncertainty": 0.002823},
    "mAlp-60GeV_ctau-1e0mm":    {"filter_efficiency": 0.998, "uncertainty": 0.001998},

    "mAlp-0p35GeV_ctau-1e1mm":  {"filter_efficiency": 0.896, "uncertainty": 0.013650},
    "mAlp-2GeV_ctau-1e1mm":     {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-7GeV_ctau-1e1mm":     {"filter_efficiency": 0.986, "uncertainty": 0.005254},
    "mAlp-12GeV_ctau-1e1mm":    {"filter_efficiency": 0.990, "uncertainty": 0.004450},
    "mAlp-30GeV_ctau-1e1mm":    {"filter_efficiency": 0.996, "uncertainty": 0.002823},
    "mAlp-60GeV_ctau-1e1mm":    {"filter_efficiency": 0.998, "uncertainty": 0.001998},

    "mAlp-0p35GeV_ctau-1e2mm":  {"filter_efficiency": 0.642, "uncertainty": 0.021440},
    "mAlp-2GeV_ctau-1e2mm":     {"filter_efficiency": 0.838, "uncertainty": 0.016480},
    "mAlp-7GeV_ctau-1e2mm":     {"filter_efficiency": 0.954, "uncertainty": 0.009368},
    "mAlp-12GeV_ctau-1e2mm":    {"filter_efficiency": 0.974, "uncertainty": 0.007117},
    "mAlp-30GeV_ctau-1e2mm":    {"filter_efficiency": 0.996, "uncertainty": 0.002823},
    "mAlp-60GeV_ctau-1e2mm":    {"filter_efficiency": 0.998, "uncertainty": 0.001998},

    "mAlp-0p35GeV_ctau-1e3mm":  {"filter_efficiency": 0.522, "uncertainty": 0.022340},
    "mAlp-2GeV_ctau-1e3mm":     {"filter_efficiency": 0.610, "uncertainty": 0.021810},
    "mAlp-7GeV_ctau-1e3mm":     {"filter_efficiency": 0.708, "uncertainty": 0.020330},
    "mAlp-12GeV_ctau-1e3mm":    {"filter_efficiency": 0.740, "uncertainty": 0.019620},
    "mAlp-30GeV_ctau-1e3mm":    {"filter_efficiency": 0.864, "uncertainty": 0.015330},
    "mAlp-60GeV_ctau-1e3mm":    {"filter_efficiency": 0.930, "uncertainty": 0.011410},

    "mAlp-0p35GeV_ctau-1e4mm":  {"filter_efficiency": 0.512, "uncertainty": 0.022350},
    "mAlp-2GeV_ctau-1e4mm":     {"filter_efficiency": 0.548, "uncertainty": 0.022260},
    "mAlp-7GeV_ctau-1e4mm":     {"filter_efficiency": 0.566, "uncertainty": 0.022170},
    "mAlp-12GeV_ctau-1e4mm":    {"filter_efficiency": 0.582, "uncertainty": 0.022060},
    "mAlp-30GeV_ctau-1e4mm":    {"filter_efficiency": 0.612, "uncertainty": 0.021790},
    "mAlp-60GeV_ctau-1e4mm":    {"filter_efficiency": 0.654, "uncertainty": 0.021270},

    "mAlp-0p35GeV_ctau-1e5mm":  {"filter_efficiency": 0.506, "uncertainty": 0.022360},
    "mAlp-2GeV_ctau-1e5mm":     {"filter_efficiency": 0.534, "uncertainty": 0.022310},
    "mAlp-7GeV_ctau-1e5mm":     {"filter_efficiency": 0.546, "uncertainty": 0.022270},
    "mAlp-12GeV_ctau-1e5mm":    {"filter_efficiency": 0.552, "uncertainty": 0.022240},
    "mAlp-30GeV_ctau-1e5mm":    {"filter_efficiency": 0.538, "uncertainty": 0.022300},
    "mAlp-60GeV_ctau-1e5mm":    {"filter_efficiency": 0.552, "uncertainty": 0.022240},
}



_mass_point_pattern = re.compile(r"mAlp-[0-9p]+GeV_ctau-[0-9e\-p]+mm")


def get_mass_point(sample_path):
  """'signals2017_new/tta_mAlp-0p35GeV_ctau-1e4mm' -> 'mAlp-0p35GeV_ctau-1e4mm'; None if not a signal point."""
  match = _mass_point_pattern.search(sample_path)
  return match.group(0) if match else None


def _get_entry(sample_path):
  mass_point = get_mass_point(sample_path)
  if mass_point is None:
    if "tta" in sample_path:
      raise ValueError(f"Could not read the ALP mass point from signal sample {sample_path}")
    return None  # data or background
  if mass_point not in gen_efficiencies:
    raise ValueError(f"No gen efficiency defined for {mass_point} (sample {sample_path})")
  return gen_efficiencies[mass_point]


def get_gen_efficiency(sample_path):
  """Filter efficiency for a sample: 1 for data and backgrounds; signal points must be listed."""
  entry = _get_entry(sample_path)
  return 1.0 if entry is None else entry["filter_efficiency"]


def get_gen_efficiency_uncertainty(sample_path, relative=False):
  """Absolute (or relative) uncertainty on the filter efficiency; 0 for data and backgrounds."""
  entry = _get_entry(sample_path)
  if entry is None:
    return 0.0
  return entry["uncertainty"] / entry["filter_efficiency"] if relative else entry["uncertainty"]