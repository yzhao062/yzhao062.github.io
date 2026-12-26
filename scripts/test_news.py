"""Check the static homepage news disclosure."""

import unittest

from prerender_pages import fold_news


class NewsTest(unittest.TestCase):
    heading = '<h2 id="news">News and Travel</h2>\n'
    awards = '<h2 id="awards">Awards</h2>\n<details><summary>More</summary></details>'

    def test_six_or_fewer(self):
        for count in (0, 5, 6):
            page = self.heading + '<p>Item</p>\n' * count + self.awards
            self.assertEqual(fold_news(page), page)

    def test_prepending_moves_the_boundary_without_losing_items(self):
        items = [f'<p id="event-{i}">Event {i}</p>\n' for i in range(8)]
        page = fold_news(self.heading + ''.join(items[1:]) + self.awards)
        updated = fold_news(page.replace(self.heading, self.heading + items[0]))
        visible, folded = updated.split('<details class="smart-details"')
        self.assertEqual(visible, self.heading + ''.join(items[:6]))
        self.assertEqual(folded.split('</summary>\n')[1],
                         ''.join(items[6:]) + '</details>\n' + self.awards)
        self.assertEqual(fold_news(updated), updated)
