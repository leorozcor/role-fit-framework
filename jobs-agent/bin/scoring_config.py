"""Load and validate a personal scoring configuration (profile/scoring-config.json).

The configuration owns the mechanical scoring rules: gates, factors, weights,
load-bearing thresholds, combined-failure rules and the asymmetry upgrade. The
reasons behind them live in profile/personal-calibration.md. The agent, the
tracker (bin/jobs) and the sheet grader (evals/graders/sheet.py) all read the
rules from here, so there is one source.

With no personal configuration, the reference configuration
(profile/scoring-config.template.json) applies: the framework's original v6.2
defaults. Its mechanics are regression-tested to give the same grades as the
grader did before configurations existed.

Status lifecycle:
  template    reference only; cannot score a real role
  draft       calibration and test scoring only (the reserved case)
  approved    may score real opportunities
  superseded  kept unchanged, to interpret assessments made with it

"unknown" never means "no constraint". An approved configuration has no gate
and no identity left unknown, and a freeze.

Standard library only, like bin/jobs.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from datetime import date
from dataclasses import dataclass, field
from pathlib import Path

PROFILE = Path(__file__).resolve().parent.parent / "profile"
PERSONAL = PROFILE / "scoring-config.json"
REFERENCE = PROFILE / "scoring-config.template.json"

STATUSES = ("template", "draft", "approved", "superseded")
EFFECTS = ("presumptive_pass", "warning")
LEVELS = ("High", "Medium", "Low")


class ConfigError(ValueError):
    """The configuration breaks a structural rule; it cannot be used at all."""


@dataclass
class Factor:
    id: str
    label: str
    weight: float
    load_bearing: bool
    warning_at_or_below: float  # effective threshold: the factor's own, else the global default


@dataclass
class CombinedRule:
    id: str
    all_of: list  # [(factor_id, at_or_below)]
    effect: str


@dataclass
class Config:
    data: dict
    path: Path | None
    config_id: str
    revision: int
    status: str
    factors: list
    presumptive_pass_min_count: int
    presumptive_pass_at_or_below: float
    combined_rules: list
    provenance_cap: float
    upgrade_factor: str | None
    upgrade_min: float
    upgrade_requires_asymmetry: int
    level_mismatch_caps_at: str
    problems: list = field(default_factory=list)  # reasons it may not score real roles

    @property
    def weights(self) -> dict:
        """Row number on the sheet (1-based, configuration order) -> weight."""
        return {i + 1: f.weight for i, f in enumerate(self.factors)}

    @property
    def labels(self) -> dict:
        return {i + 1: f.label for i, f in enumerate(self.factors)}

    def position(self, factor_id: str) -> int | None:
        for i, f in enumerate(self.factors):
            if f.id == factor_id:
                return i + 1
        return None

    @property
    def fingerprint(self) -> str:
        """Short hash of the rules, so an assessment can name exactly what scored it."""
        body = {k: v for k, v in self.data.items() if not k.startswith("_")}
        canon = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        return hashlib.sha256(canon.encode()).hexdigest()[:12]

    @property
    def ref(self) -> str:
        """What a sheet and the tracker record: id, revision and fingerprint."""
        return f"{self.config_id}@{self.revision}#{self.fingerprint}"

    @property
    def can_score_real_roles(self) -> bool:
        return self.status == "approved" and not self.problems


def _num(x, what):
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise ConfigError(f"{what} must be a number, not {x!r}")
    if isinstance(x, float) and not math.isfinite(x):
        raise ConfigError(f"{what} must be finite")
    return x


def parse(data: dict, path: Path | None = None) -> Config:
    if not isinstance(data, dict):
        raise ConfigError("configuration must be a JSON object")
    status = data.get("status")
    if status not in STATUSES:
        raise ConfigError(f"status must be one of {', '.join(STATUSES)}, not {status!r}")
    cid = data.get("config_id")
    if not isinstance(cid, str) or not cid.strip():
        raise ConfigError("config_id is required")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", cid):
        raise ConfigError("config_id may contain letters, digits, dot, underscore and hyphen")
    rev = data.get("revision", 0)
    if isinstance(rev, bool) or not isinstance(rev, int) or rev < 0:
        raise ConfigError("revision must be a whole number, 0 or more")

    lbr = data.get("load_bearing_rules") or {}
    default_warn = _num(lbr.get("warning_at_or_below", 4), "load_bearing_rules.warning_at_or_below")
    pp = lbr.get("presumptive_pass") or {}
    pp_count = pp.get("min_count", 2)
    if isinstance(pp_count, bool) or not isinstance(pp_count, int) or pp_count < 1:
        raise ConfigError("load_bearing_rules.presumptive_pass.min_count must be a whole number, 1 or more")
    pp_at = _num(pp.get("at_or_below", 3), "load_bearing_rules.presumptive_pass.at_or_below")

    raw = data.get("factors")
    if not isinstance(raw, list) or not raw:
        raise ConfigError("factors must be a non-empty list")
    factors, seen = [], set()
    for i, f in enumerate(raw, 1):
        if not isinstance(f, dict):
            raise ConfigError(f"factor {i} must be an object")
        fid = f.get("id")
        if not isinstance(fid, str) or not fid.strip():
            raise ConfigError(f"factor {i} has no id")
        if fid in seen:
            raise ConfigError(f"factor id {fid!r} appears twice")
        seen.add(fid)
        w = _num(f.get("weight"), f"factor {fid} weight")
        if w <= 0:
            raise ConfigError(f"factor {fid} weight must be above 0 (drop the factor instead)")
        warn = f.get("warning_at_or_below", default_warn)
        factors.append(Factor(fid, str(f.get("label") or fid), w, bool(f.get("load_bearing")),
                              _num(warn, f"factor {fid} warning_at_or_below")))
    total = sum(f.weight for f in factors)
    if abs(total - 100) > 1e-9:
        raise ConfigError(f"weights sum to {total:g}, not 100")

    rules = []
    for j, r in enumerate(data.get("combined_failure_rules") or [], 1):
        rid = r.get("id") or f"rule-{j}"
        conds = r.get("all_of")
        if not isinstance(conds, list) or len(conds) < 2:
            raise ConfigError(f"combined rule {rid}: all_of needs two or more conditions")
        pairs = []
        for c in conds:
            if c.get("factor") not in seen:
                raise ConfigError(f"combined rule {rid} names unknown factor {c.get('factor')!r}")
            pairs.append((c["factor"], _num(c.get("at_or_below"), f"combined rule {rid} at_or_below")))
        eff = r.get("effect", "presumptive_pass")
        if eff not in EFFECTS:
            raise ConfigError(f"combined rule {rid}: effect must be one of {', '.join(EFFECTS)}")
        rules.append(CombinedRule(rid, pairs, eff))

    up = (data.get("asymmetry") or {}).get("upgrade") or {}
    up_factor = up.get("requires_factor")
    if up_factor is not None and up_factor not in seen:
        raise ConfigError(f"asymmetry upgrade requires factor {up_factor!r}, which the configuration does not have")

    caps = (data.get("candidate_fit") or {}).get("level_mismatch_caps_at", "Medium")
    if caps not in LEVELS:
        raise ConfigError(f"candidate_fit.level_mismatch_caps_at must be one of {', '.join(LEVELS)}")

    ev = data.get("evidence_rules") or {}
    cfg = Config(
        data=data, path=path, config_id=cid, revision=rev, status=status, factors=factors,
        presumptive_pass_min_count=pp_count, presumptive_pass_at_or_below=pp_at, combined_rules=rules,
        provenance_cap=_num(ev.get("score_above_needs_demonstrated_or_strong_reported", 6), "evidence_rules cap"),
        upgrade_factor=up_factor, upgrade_min=_num(up.get("requires_score_at_least", 7), "asymmetry upgrade score"),
        upgrade_requires_asymmetry=up.get("requires_asymmetry", 2), level_mismatch_caps_at=caps,
    )
    cfg.problems = readiness_problems(cfg)
    return cfg


def _filled(value):
    return isinstance(value, str) and value.strip().lower() not in ("", "unknown")


def _date(value):
    try:
        return date.fromisoformat(value)
    except (ValueError, TypeError):
        return None


def readiness_problems(cfg: Config) -> list:
    """Why this configuration may not score real roles. Empty means it may."""
    d, out = cfg.data, []
    if cfg.status == "template":
        out.append("status is template: reference only")
    if cfg.status == "draft":
        out.append("status is draft: calibration and test scoring only")
    if cfg.status == "superseded":
        out.append("status is superseded: kept only to interpret older assessments")
    if cfg.status in ("approved", "draft"):
        gates = d.get("gates")
        if not isinstance(gates, list) or not gates:
            out.append("provide the gates, including the role reality check")
            gates = []
        seen = set()
        for g in gates:
            if not isinstance(g, dict) or not _filled(g.get("id")) or g["id"] in seen:
                out.append("each gate needs a unique id")
                continue
            gid = g["id"]
            seen.add(gid)
            if g.get("status") == "none" and gid != "role_real":
                continue
            if g.get("status") != "set":
                out.append(f"gate {gid} is unknown or incomplete (unknown is not 'no constraint')")
            elif g.get("type") == "pay":
                amount = g.get("amount")
                if (type(amount) not in (int, float) or not 0 < amount < math.inf
                        or not all(_filled(g.get(k)) for k in ("currency", "period"))
                        or not g.get("counted_components")):
                    out.append(f"gate {gid} needs a positive amount, currency, period and counted components")
            elif g.get("type") == "text" and not _filled(g.get("rule")):
                out.append(f"gate {gid} needs a rule")
            elif g.get("type") == "list" and not (isinstance(g.get("items"), list)
                                                  and g["items"] and all(map(_filled, g["items"]))):
                out.append(f"gate {gid} needs items or an explicit none")
            elif g.get("type") not in ("pay", "text", "list", "standard"):
                out.append(f"gate {gid} needs a recognized type")
        for missing in sorted({"pay_floor", "geography", "role_real", "no_dealbreakers"} - seen):
            out.append(f"missing gate {missing}: retain the template id and state any explicit absence of constraints")
        identity = d.get("identity") or {}
        if identity.get("status") != "set" or not all(_filled(identity.get(k)) for k in
                ("current_function", "current_level", "target_function", "target_level")):
            out.append("identity needs status set and current and target functions and levels")
        if cfg.status == "approved":
            approved = _date(d.get("approved_on"))
            if not approved:
                out.append("approved_on needs a valid date")
            fr = d.get("frozen_until") or {}
            end, count = _date(fr.get("date")), fr.get("tagged_outcomes")
            if not ((end and approved and end > approved) or (type(count) is int and count > 0)):
                out.append("freeze until a date after approval or a positive number of tagged outcomes")
    for t in (d.get("identity") or {}).get("declared_transitions") or []:
        if not _date(t.get("declared_on")) or not _filled(t.get("to")):
            out.append("a declared transition needs 'to' and a valid 'declared_on' date")
    return out


def load(path: Path | str) -> Config:
    path = Path(path)
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        raise ConfigError(f"{path.name} is not valid JSON: {e}") from e
    try:
        return parse(data, path)
    except (TypeError, AttributeError) as e:
        raise ConfigError("check the nested objects and lists against the template") from e


def reference() -> Config:
    return load(REFERENCE)


def active() -> Config:
    """The personal configuration if there is one, otherwise the reference."""
    return load(PERSONAL) if PERSONAL.exists() else reference()


ARCHIVE = PROFILE / "configs"  # superseded configurations, one file per revision: <config_id>@<revision>.json


def for_assessment(ref: str | None) -> Config:
    """The configuration an assessment was made with, so old sheets are judged by their own rules.

    ref is what the sheet states ("id@revision#fingerprint"). If that revision is archived in
    profile/configs/, it is used; otherwise the active configuration.
    """
    if ref:
        stem = ref.split("#", 1)[0]
        p = ARCHIVE / f"{stem}.json"
        if p.exists():
            return load(p)
    return active()
