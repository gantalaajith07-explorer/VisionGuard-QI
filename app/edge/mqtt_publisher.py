from __future__ import annotations

import json
import logging
from typing import Any

from app.detection.events import DetectionEvent
from app.utils.config import MqttConfig

LOGGER = logging.getLogger(__name__)


class MqttPublisher:
    def __init__(self, config: MqttConfig) -> None:
        self.config = config
        self.client: Any = None
        if not config.enabled:
            return
        try:
            import paho.mqtt.client as mqtt
        except ImportError:
            LOGGER.warning("MQTT enabled but paho-mqtt is not installed")
            return
        self.client = mqtt.Client()
        self.client.connect(config.host, config.port, keepalive=60)
        self.client.loop_start()

    def publish(self, event: DetectionEvent) -> None:
        if not self.client:
            return
        self.client.publish(self.config.topic, json.dumps(event.to_dict()), qos=1)

    def close(self) -> None:
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()

