"""Claims handler agent for automating insurance claim queue processing."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Decision:
    """Decision result for a single queued claim request."""

    claim_id: str
    status: str
    reason: str


class ClaimsHandlerAgent:
    """Automates triage decisions for incoming insurance claim requests."""

    def __init__(self, auto_approval_limit: float = 5000.0) -> None:
        self.auto_approval_limit = auto_approval_limit

    def process_queue(self, queue: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Process all queued claim requests and return triage decisions."""

        decisions: list[dict[str, Any]] = []

        for index, request in enumerate(queue, start=1):
            claim_id = f"CLM-{index:06d}"
            decision = self._decide(claim_id, request)
            decisions.append(
                {
                    "claim_id": decision.claim_id,
                    "status": decision.status,
                    "reason": decision.reason,
                    "request": request,
                }
            )

        return decisions

    def _decide(self, claim_id: str, request: dict[str, Any]) -> Decision:
        """Apply automated claim triage rules for a single request."""

        required_fields = ("claimant_id", "policy_id", "claim_type", "amount")
        missing_fields = [field for field in required_fields if field not in request]

        if missing_fields:
            return Decision(
                claim_id=claim_id,
                status="rejected",
                reason=f"Missing required fields: {', '.join(missing_fields)}",
            )

        amount = request["amount"]

        if not isinstance(amount, (int, float)) or amount <= 0:
            return Decision(
                claim_id=claim_id,
                status="rejected",
                reason="Claim amount must be a positive number",
            )

        if amount <= self.auto_approval_limit:
            return Decision(
                claim_id=claim_id,
                status="approved",
                reason="Auto-approved within policy limit",
            )

        return Decision(
            claim_id=claim_id,
            status="needs_manual_review",
            reason="Amount exceeds auto-approval limit",
        )
