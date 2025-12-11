import unittest
import app as tetsted_app
import json


class FlaskAppTests(unittest.TestCase):
    def setUp(self):
        tetsted_app.app.config['TESTING'] = True
        self.app = tetsted_app.app.test_client()


    def test_area(self):
        r = self.app.get('/circle_area?r=4')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, b'12.566')

if __name__ == '__main__':
    unittest.main()
