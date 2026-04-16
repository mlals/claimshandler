import unittest

from claims_handler_agent import ClaimsHandlerAgent


class TestClaimsHandlerAgent(unittest.TestCase):
    def test_process_queue_assigns_statuses_for_mixed_claims(self) -> None:
        agent = ClaimsHandlerAgent(auto_approval_limit=5000)
        queue = [
            {
                "claimant_id": "cust-1",
                "policy_id": "pol-1",
                "claim_type": "medical",
                "amount": 1250,
            },
            {
                "claimant_id": "cust-2",
                "policy_id": "pol-2",
                "claim_type": "auto",
                "amount": 12000,
            },
            {
                "claimant_id": "cust-3",
                "policy_id": "pol-3",
                "claim_type": "property",
                "amount": -10,
            },
        ]

        result = agent.process_queue(queue)

        self.assertEqual(result[0]["claim_id"], "CLM-000001")
        self.assertEqual(result[0]["status"], "approved")
        self.assertEqual(result[1]["status"], "needs_manual_review")
        self.assertEqual(result[2]["status"], "rejected")

    def test_process_queue_rejects_missing_fields(self) -> None:
        agent = ClaimsHandlerAgent()
        queue = [{"claimant_id": "cust-4", "amount": 50}]

        result = agent.process_queue(queue)

        self.assertEqual(result[0]["status"], "rejected")
        self.assertIn("Missing required fields", result[0]["reason"])

    def test_process_queue_with_empty_queue(self) -> None:
        agent = ClaimsHandlerAgent()

        result = agent.process_queue([])

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
