import unittest
from check_aos_public_sections import Page


class PageChecks(unittest.TestCase):
    def check(self, html):
        page = Page('example/example.github.io')
        page.feed(html)
        return page.violations()

    def test_paths_and_script_names_in_text_and_links(self):
        for value in ('/home/user/file', '~/folder', '/dev/shm/file', 'runner.py', 'run.sh', '/ho<b>me</b>/user'):
            with self.subTest(value=value):
                self.assertTrue(self.check(f'<p>{value}</p>'))
        for href in ('/home/user/file', '~/folder', '/dev/shm/file', 'run.py?x=1', '%2Fhome%2Fuser'):
            with self.subTest(href=href):
                self.assertTrue(self.check(f'<a href="{href}">link</a>'))

    def test_account_links(self):
        self.assertTrue(self.check('<a href="https://github.com/EXAMPLE/other/blob/main/file">x</a>'))
        self.assertTrue(self.check('<a href="//github.com/example/other">x</a>'))
        self.assertFalse(self.check('<a href="https://github.com/example/example.github.io/blob/main/file">x</a>'))
        self.assertFalse(self.check('<a href="https://github.com/other/project">x</a>'))

    def test_scripts_and_styles_are_ignored(self):
        self.assertFalse(self.check('<script>run.py /home/user</script><style>~/a</style><p>safe</p>'))
        self.assertTrue(self.check('<h2>Reproduce and inspect</h2>'))


if __name__ == '__main__':
    unittest.main()
