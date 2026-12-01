import unittest
from decimal import Decimal
from types import SimpleNamespace
from app.pricing import calculate_configuration, package_prices, pricing_options


class PricingTests(unittest.TestCase):
    def setUp(self):
        self.service = SimpleNamespace(category="Portrait", name="Portrait", min_price_eur=Decimal("100"), max_price_eur=Decimal("300"))

    def test_packages_stay_ordered_inside_narrow_price_range(self):
        amounts = list(package_prices(Decimal("105"), Decimal("106")).values())
        self.assertEqual(amounts, sorted(amounts))
        self.assertTrue(all(Decimal("105") <= amount <= Decimal("106") for amount in amounts))

    def test_extras_discount_does_not_discount_the_base_package(self):
        result = calculate_configuration(self.service, "essential", ["extra_hour", "second_location", "prints"], "en")
        self.assertEqual(result["addons_total_eur"], Decimal("200"))
        self.assertEqual(result["discount_eur"], Decimal("20"))
        self.assertEqual(result["estimated_total_eur"], Decimal("280"))

    def test_invalid_or_repeated_options_are_rejected(self):
        for package, addons in [("invented", []), ("essential", ["invented"]), ("essential", ["prints", "prints"])]:
            with self.subTest(package=package, addons=addons), self.assertRaises(ValueError):
                calculate_configuration(self.service, package, addons)

    def test_all_languages_have_identical_prices(self):
        for lang in ("de", "en", "ru"):
            options = pricing_options(self.service, lang)
            self.assertEqual([p["price_eur"] for p in options["packages"]], [Decimal("100"), Decimal("180"), Decimal("300")])
            self.assertEqual(len(options["addons"]), 5)


if __name__ == "__main__":
    unittest.main()
