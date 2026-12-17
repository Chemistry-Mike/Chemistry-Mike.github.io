import unittest
from check_p53_poster import parse

class PosterParserTests(unittest.TestCase):
    def test_self_closing_head_and_figure_tags(self):
        page = parse('<html><head><meta charset="utf-8"/><link href="/main.css" rel="stylesheet"/></head><body><main><figure><a href="/figure.png"><img src="/figure.png" alt="Scientific figure" width="100" height="50"/></a><figcaption>Caption<br/>Units in nm</figcaption></figure><hr/></main></body></html>')
        self.assertEqual(page.figure_count, 1)
        self.assertIn('/figure.png', page.urls)

    def test_svg_and_table(self):
        page = parse('<main><svg><path d="M0 0"/></svg><table data-poster-table="test"><thead><tr><th>Model</th><th>Error</th></tr></thead><tbody><tr><th scope="row">AF3</th><td>0.453</td></tr></tbody></table></main>')
        self.assertEqual(page.tables['test'], [['Model', 'Error'], ['AF3', '0.453']])

    def test_malformed_structure_still_fails(self):
        with self.assertRaises(AssertionError):
            parse('<main><figure></main>')

if __name__ == '__main__':
    unittest.main()
