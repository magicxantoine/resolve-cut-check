import unittest
from pathlib import Path
from cutcheck import report

demo = Path(__file__).with_name('demo.edl').read_text().splitlines()


class TestReport(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(report(demo), ['002  01:00:08:00 -> 01:00:17:12  9.48s',
                                        '1 of 2 cuts exceed 8s'])

    def test_audio(self):
        self.assertEqual(report(demo + [demo[-1].replace(' V ', ' A ')]), report(demo))

    def test_custom(self):
        self.assertEqual(report(demo, 24, 10), ['0 of 2 cuts exceed 10s'])

    def test_invalid(self):
        for line in ['FCM: DROP FRAME', demo[-1].replace(' C ', ' D '),
                     demo[-1].replace('17:12', '17:25')]:
            with self.assertRaises(ValueError):
                report(demo + [line])
