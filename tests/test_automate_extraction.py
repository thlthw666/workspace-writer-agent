import importlib.util
import unittest
from pathlib import Path
from types import SimpleNamespace

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "automate_extraction.py"
spec = importlib.util.spec_from_file_location("automate_extraction", MODULE_PATH)
automate_extraction = importlib.util.module_from_spec(spec)
spec.loader.exec_module(automate_extraction)


class RouteDecisionTests(unittest.TestCase):
    def test_requires_url_and_intent(self):
        result = automate_extraction.build_route_decision("帮我看看这篇 https://example.com/a")
        self.assertFalse(result["should_route"])
        self.assertEqual(result["intent_terms"], [])
        self.assertEqual(result["matched_url"], "https://example.com/a")

    def test_wechat_message_routes_to_skill(self):
        result = automate_extraction.build_route_decision(
            "把这篇文章萃取后入库 https://mp.weixin.qq.com/s/abc123"
        )
        self.assertTrue(result["should_route"])
        self.assertEqual(result["fetch_mode"], "wechat-reader")
        self.assertIn("萃取", result["intent_terms"])

    def test_generic_article_uses_web_fetch_mode(self):
        result = automate_extraction.build_route_decision(
            "请把这篇文章抽卡并写入多维表格 https://example.com/post"
        )
        self.assertTrue(result["should_route"])
        self.assertEqual(result["fetch_mode"], "web_fetch")
        self.assertEqual(result["matched_url"], "https://example.com/post")


class ExecutionPlanTests(unittest.TestCase):
    def test_wechat_can_auto_run(self):
        route = automate_extraction.build_route_decision(
            "把这篇文章萃取后入库 https://mp.weixin.qq.com/s/abc123"
        )
        plan = automate_extraction.build_execution_plan(route, SimpleNamespace(article_md_path=None))
        self.assertTrue(plan["can_auto_run"])
        self.assertIn("wechat-reader", plan["route"]["reasons"][-1])

    def test_generic_url_requires_prefetch_without_md(self):
        route = automate_extraction.build_route_decision(
            "把这篇文章提炼后入库 https://example.com/post"
        )
        plan = automate_extraction.build_execution_plan(route, SimpleNamespace(article_md_path=None))
        self.assertFalse(plan["can_auto_run"])
        self.assertIn("web_fetch", plan["next_action"])

    def test_generic_url_with_md_can_auto_run(self):
        route = automate_extraction.build_route_decision(
            "把这篇文章提炼后入库 https://example.com/post"
        )
        plan = automate_extraction.build_execution_plan(
            route,
            SimpleNamespace(article_md_path="/tmp/article.md"),
        )
        self.assertTrue(plan["can_auto_run"])


if __name__ == "__main__":
    unittest.main()
