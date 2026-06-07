from __future__ import annotations

import argparse
import json
import logging

from app.detection.events import DetectionEvent
from app.storage.db import DetectionStore
from app.utils.config import load_config
from app.utils.logging import configure_logging

LOGGER = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="Subscribe to VisionGuard MQTT detections and log them.")
    parser.add_argument("--host", default=None)
    parser.add_argument("--port", type=int, default=None)
    parser.add_argument("--topic", default=None)
    args = parser.parse_args()

    try:
        import paho.mqtt.client as mqtt
    except ImportError as exc:
        raise RuntimeError("paho-mqtt is not installed. Install dependencies with: pip install -r requirements.txt") from exc

    configure_logging()
    config = load_config()
    store = DetectionStore(config.database_path)

    host = args.host or config.mqtt.host
    port = args.port or config.mqtt.port
    topic = args.topic or config.mqtt.topic

    def on_message(_client, _userdata, msg):
        payload = json.loads(msg.payload.decode("utf-8"))
        event = DetectionEvent(**payload)
        store.insert_detection(event)
        LOGGER.info("Logged MQTT event: %s", event.to_dict())

    client = mqtt.Client()
    client.on_message = on_message
    client.connect(host, port, keepalive=60)
    client.subscribe(topic)
    LOGGER.info("Subscribed to mqtt://%s:%s/%s", host, port, topic)
    client.loop_forever()


if __name__ == "__main__":
    main()

