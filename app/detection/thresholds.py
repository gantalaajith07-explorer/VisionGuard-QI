from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ThresholdDecision:
    accepted: bool
    threshold: float
    confidence: float
    defect_class: str


class ClassThresholds:
    def __init__(self, default_threshold: float, per_class: dict[str, float] | None = None) -> None:
        self.default_threshold = default_threshold
        self.per_class = per_class or {}

    def evaluate(self, defect_class: str, confidence: float) -> ThresholdDecision:
        threshold = self.per_class.get(defect_class, self.default_threshold)
        return ThresholdDecision(
            accepted=confidence >= threshold,
            threshold=threshold,
            confidence=confidence,
            defect_class=defect_class,
        )

