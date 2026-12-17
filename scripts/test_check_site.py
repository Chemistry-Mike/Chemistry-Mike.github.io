"""Regression tests for the rendered-site link checker (no third-party dependencies)."""
import tempfile
import unittest
from pathlib import Path
from check_site import target_exists

class SiteLinks(unittest.TestCase):
    def test_jekyll_and_pages_routes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('index.html', 'publication/paper.html', 'teaching/course.html',
                         'research/topic/index.html', 'images/figure.png', 'files/paper.pdf'):
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('fixture')
            page = root / 'research/topic/index.html'
            for url in ('/publication/paper', '/teaching/course', '/research/topic/',
                        '/publication/paper.html', '/images/figure.png?v=123',
                        '/files/paper.pdf', '../../publication/paper', '#section',
                        'mailto:test@example.com', 'https://example.com'):
                with self.subTest(url=url):
                    self.assertTrue(target_exists(root, page, url))
            for url in ('/publication/missing', '/teaching/missing', '/images/missing.png',
                        '/files/missing.pdf', '/publication/paper/', '/images/figure'):
                with self.subTest(url=url):
                    self.assertFalse(target_exists(root, page, url))

if __name__ == '__main__':
    unittest.main()
