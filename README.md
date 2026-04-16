# claimshandler

A lightweight claims handler agent for insurers that automates incoming claim requests in a queue.

## What it does

`ClaimsHandlerAgent` processes each queued claim and returns an automated triage decision:

- `approved` when the claim amount is within the auto-approval threshold
- `needs_manual_review` when the amount exceeds that threshold
- `rejected` when required fields are missing or the amount is invalid

## Quick usage

```python
from claims_handler_agent import ClaimsHandlerAgent

queue = [
    {"claimant_id": "cust-1", "policy_id": "pol-1", "claim_type": "medical", "amount": 1250},
    {"claimant_id": "cust-2", "policy_id": "pol-2", "claim_type": "auto", "amount": 12000},
]

agent = ClaimsHandlerAgent(auto_approval_limit=5000)
results = agent.process_queue(queue)
```

## Run tests

```bash
python -m unittest discover -s tests -v
```
