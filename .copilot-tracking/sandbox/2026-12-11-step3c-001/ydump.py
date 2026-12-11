"""YAML dump helpers that keep the plan's block style and round-trip every value exactly."""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import validate_plan_amendment as v  # noqa: E402,F401


class PlanDumper(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


def _str(dumper, data):
    if "\n" in data and "\r" not in data and not any(ln != ln.rstrip(" \t") for ln in data.split("\n")) \
            and "\t" not in data and not data.startswith((" ", "\n")):
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", data)


PlanDumper.add_representer(str, _str)


def dump(data) -> str:
    return yaml.dump(data, Dumper=PlanDumper, sort_keys=False, default_flow_style=False, width=200, allow_unicode=True).rstrip("\n")


def load(text):
    return v.load(text)
