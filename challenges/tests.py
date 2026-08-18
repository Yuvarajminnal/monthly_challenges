from django.test import TestCase
from django.urls import reverse


class IndexViewTests(TestCase):
    def test_index_returns_200(self):
        response = self.client.get('/challenges/')
        self.assertEqual(response.status_code, 200)

    def test_index_lists_months(self):
        response = self.client.get('/challenges/')
        self.assertContains(response, 'January')
        self.assertContains(response, 'December')


class MonthlyChallengeViewTests(TestCase):
    def test_valid_month_returns_challenge(self):
        response = self.client.get('/challenges/january/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Eat no meat')

    def test_invalid_month_returns_404(self):
        response = self.client.get('/challenges/not-a-month/')
        self.assertEqual(response.status_code, 404)

    def test_monthly_challenge_url_name(self):
        url = reverse('monthly_challenge', args=['march'])
        self.assertEqual(url, '/challenges/march/')


