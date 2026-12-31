import re
import unittest
from sessionflow import Preference
from sessionflow.pilot import load_pilot, pilot_variants, preview_pilot, summarize_pilot

URIFRONT_KEY_RE = re.compile(r"^urn:szybkawycena:view:[a-z0-9-]+:[1-9][0-9]*$")


class SzybkaWycenaPilotTests(unittest.TestCase):
    def setUp(self):
        self.data = load_pilot()

    def test_synthetic_only_no_pii_fields(self):
        self.assertTrue(self.data["synthetic"])
        self.assertFalse(self.data["contains_customer_data"])
        forbidden = {"customer_id", "email", "phone", "pesel", "name"}
        self.assertTrue(forbidden.isdisjoint(self.data["sample_quote"].keys()))
        self.assertTrue(forbidden.isdisjoint(self.data["sample_quote"]["params"].keys()))

    def test_same_contract_and_urifront_keys(self):
        variants = pilot_variants(self.data)
        self.assertEqual(len({v.contract for v in variants}), 1)
        for item in self.data["variants"]:
            self.assertRegex(item["urifront_view"], URIFRONT_KEY_RE)

    def test_new_session_offers_latest_non_authoritative(self):
        res = preview_pilot(self.data)
        self.assertEqual(res["state"], "OFFER_INITIAL")
        self.assertEqual(res["variant"], "szybkawycena-simple-v2")
        self.assertFalse(res["authority"])

    def test_offer_simpler_from_base(self):
        res = preview_pilot(
            self.data,
            Preference(current="szybkawycena-base-v1", request_simpler=True),
        )
        self.assertEqual(res["state"], "OFFER_SIMPLER")
        self.assertEqual(res["candidate"], "szybkawycena-simple-v2")
        self.assertFalse(res["authority"])

    def test_retain_current_keeps_base(self):
        res = preview_pilot(
            self.data,
            Preference(current="szybkawycena-base-v1", retain_current=True, opted_in=True),
        )
        self.assertEqual(res["state"], "KEEP_CURRENT")
        self.assertEqual(res["variant"], "szybkawycena-base-v1")
        self.assertFalse(res["authority"])

    def test_aggregate_suppresses_small_cohort(self):
        summary = summarize_pilot(self.data, minimum=5)
        by_name = {row["variant"]: row for row in summary}
        self.assertEqual(by_name["szybkawycena-base-v1"]["completion_rate"], 0.7)
        self.assertEqual(by_name["szybkawycena-simple-v2"]["completion_rate"], 0.85)
        self.assertEqual(
            by_name["szybkawycena-tiny-check"],
            {"variant": "szybkawycena-tiny-check", "state": "INSUFFICIENT_SAMPLE"},
        )
