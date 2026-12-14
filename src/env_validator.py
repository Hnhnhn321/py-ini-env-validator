"""Parse .env files and validate missing, empty, or unexpected keys."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ValidationResult:
    missing_keys: tuple[str, ...]
    empty_keys: tuple[str, ...]
    extra_keys: tuple[str, ...]

    @property
    def is_valid(self) -> bool:
        return not self.missing_keys and not self.empty_keys


def parse_env(text: str) -> dict[str, str]:
    """Parse KEY=VALUE lines, ignoring comments and stripping surrounding quotes."""
    values: dict[str, str] = {}
    for line_no, raw_line in enumerate(text.splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"Malformed line {line_no}: missing '='")
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            val = val[1:-1]
        values[key] = val
    return values


def validate_env(env_text: str, example_text: str) -> ValidationResult:
    """Compare an .env file against an .env.example template."""
    actual = parse_env(env_text)
    expected = parse_env(example_text)

    missing = tuple(sorted(k for k in expected if k not in actual))
    empty = tuple(sorted(k for k in expected if k in actual and actual[k] == ""))
    extra = tuple(sorted(k for k in actual if k not in expected))
    return ValidationResult(missing_keys=missing, empty_keys=empty, extra_keys=extra)
