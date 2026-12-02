from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import logging
from pathlib import Path
import sys
import yaml

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("laundrypulse.config")


@dataclass
class MqttConfig:
    broker_host: str
    broker_port: int
    topic_prefix: str


@dataclass
class AppConfig:
    service_name: str
    environment: str
    heartbeat_interval_sec: int
    mqtt: MqttConfig
    devices: list[str]


def load_config(config_path: Path) -> AppConfig:
    """Read a YAML file, validate required sections, and return a typed AppConfig."""
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with config_path.open("r", encoding="utf-8") as f:
        raw_data: dict = yaml.safe_load(f) or {}

    service_sec = raw_data["service"]
    mqtt_sec = raw_data["mqtt"]
    devices_list: list[str] = raw_data.get("devices", [])

    mqtt_cfg = MqttConfig(
        broker_host=str(mqtt_sec["broker_host"]),
        broker_port=int(mqtt_sec["broker_port"]),
        topic_prefix=str(mqtt_sec["topic_prefix"]),
    )

    return AppConfig(
        service_name=str(service_sec["name"]),
        environment=str(service_sec["environment"]),
        heartbeat_interval_sec=int(service_sec["heartbeat_interval_sec"]),
        mqtt=mqtt_cfg,
        devices=devices_list,
    )


def main() -> None:
    utc_now = datetime.now(timezone.utc).isoformat()
    config_file = Path("config/app.yaml")

    logger.info("Starting config check at %s", utc_now)

    try:
        cfg = load_config(config_file)
    except FileNotFoundError as exc:
        logger.error("Missing config file: %s", exc)
        sys.exit(1)
    except yaml.YAMLError as exc:
        logger.error("Invalid YAML syntax in %s: %s", config_file, exc)
        sys.exit(1)
    except KeyError as exc:
        logger.error("Missing required config key: %s", exc)
        sys.exit(1)

    logger.info(
        "Loaded '%s' (%s) — %d devices configured",
        cfg.service_name,
        cfg.environment,
        len(cfg.devices),
    )

    print("\n--- Parsed Settings (JSON view) ---")
    print(json.dumps(asdict(cfg), indent=2))

    print("\n--- Monitored Devices ---")
    for idx, device in enumerate(cfg.devices, start=1):
        print(f"  {idx}. {device} -> topic: {cfg.mqtt.topic_prefix}/{device}/heartbeat")


if __name__ == "__main__":
    main()
