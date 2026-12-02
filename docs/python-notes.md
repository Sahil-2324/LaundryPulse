# Python Refresher Notes (Day 7)

| Concept / Tool | Purpose | Example |
| :--- | :--- | :--- |
| `@dataclass` | Define clean, typed configuration/data models without boilerplate `__init__`. | `@dataclass class MqttConfig:` |
| `yaml.safe_load()` | Parse YAML configuration files safely into Python `dict`/`list` objects. | `raw = yaml.safe_load(f)` |
| `json.dumps(..., indent=2)` | Serialize Python dicts/dataclasses (`asdict()`) into readable JSON strings. | `json.dumps(asdict(cfg), indent=2)` |
| `datetime.now(timezone.utc)` | Generate timezone-aware UTC timestamps for reliable service telemetry. | `datetime.now(timezone.utc).isoformat()` |
| `logging.getLogger()` | Emit structured, leveled log messages (`INFO`, `WARNING`, `ERROR`). | `logger.info("Loaded config")` |
| `try / except` | Catch expected runtime errors (`FileNotFoundError`, `KeyError`, `YAMLError`) cleanly. | `except FileNotFoundError as exc:` |
