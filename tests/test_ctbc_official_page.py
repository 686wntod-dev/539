import unittest
from probe_ctbc_official_page import parse_539_record

class CtbcOfficialPageParserTests(unittest.TestCase):
    def test_parses_539_official_result_section(self):
        html = """
        <html><body>
        <div>遊 戲 今彩539</div>
        <div>期 別 第 115000291 期</div>
        <div>開獎日期 民國 115 年 12 月 2 日</div>
        <div>本期中獎號碼</div>
        <div>依大小順序排列：17 19 30 38 39</div>
        </body></html>
        """
        got = parse_539_record(html)
        self.assertEqual(got["official_issue_id"], "115000291")
        self.assertEqual(got["draw_date"], "2026-12-02")
        self.assertEqual(got["numbers_sorted"], [17, 19, 30, 38, 39])
        self.assertEqual(got["promotion_status"], "APPEND_CANDIDATE_ONLY_NOT_PROMOTED")

    def test_rejects_duplicate_or_out_of_range_numbers(self):
        html = """
        遊 戲 今彩539 期 別 第 115000291 期
        開獎日期 民國 115 年 12 月 2 日
        依大小順序排列：17 17 30 38 39
        """
        with self.assertRaises(ValueError):
            parse_539_record(html)

    def test_rejects_missing_539_section(self):
        with self.assertRaises(ValueError):
            parse_539_record("<html><body>沒有今彩539資料</body></html>")

if __name__ == "__main__":
    unittest.main()
