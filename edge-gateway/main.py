from datetime import datetime, timezone
import logging
import signal
import sys
import threading

# Configure structured logging for systemd / journalctl
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger("laundrypulse.edge-gateway")

stop_event = threading.Event()


def handle_shutdown(signum: int, _frame) -> None:
    sig_name = signal.Signals(signum).name
    logger.info("Received %s (%d); shutting down heartbeat loop cleanly...", sig_name, signum)
    stop_event.set()


def run_heartbeat(interval_sec: float = 5.0) -> None:
    seq = 0
    logger.info("Heartbeat service started (interval=%.1fs)", interval_sec)

    while not stop_event.is_set():
        seq += 1
        ts = datetime.now(timezone.utc).isoformat()
        logger.info("heartbeat seq=%d ts=%s", seq, ts)

        # Wait up to interval_sec, waking immediately if SIGTERM/SIGINT arrives
        stop_event.wait(timeout=interval_sec)

    logger.info("Heartbeat service stopped cleanly after seq=%d", seq)


def main() -> None:
    signal.signal(signal.SIGTERM, handle_shutdown)
    signal.signal(signal.SIGINT, handle_shutdown)

    try:
        run_heartbeat(interval_sec=5.0)
    except Exception:
        logger.exception("Unhandled exception in heartbeat service")
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()
