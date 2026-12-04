from django.test import TestCase, Client
from django.urls import reverse
from portfolio.models import ContactMessage

class PortfolioTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_page_renders_successfully(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Divelyn C. Remollo")
        self.assertContains(response, "DIVELYN")
        self.assertContains(response, "BSCS Student")
        self.assertContains(response, "Bachelor of Science in Computer Science")
        self.assertContains(response, "formal_profile.jpg")
        self.assertContains(response, "computer_lab.jpg")
        self.assertContains(response, "campus_life.jpg")
        self.assertContains(response, "glam_portrait.jpg")
        self.assertContains(response, "festival_event.jpg")
        self.assertContains(response, "lifestyle_cafe.jpg")
        self.assertContains(response, "Basic Computer Skills")
        self.assertContains(response, "Basic Programming")
        self.assertContains(response, "HTML &amp; CSS")
        self.assertContains(response, "Basic Web Designing")
        self.assertContains(response, "Microsoft Word &amp; WPS Office")
        self.assertContains(response, "Python")
        self.assertContains(response, "Django")
        self.assertContains(response, "Exploring Technology")
        self.assertContains(response, "Cooking")
        self.assertContains(response, "Dancing")
        self.assertContains(response, "Singing")

    def test_contact_form_ajax_submission(self):
        payload = {
            'name': 'Sarah Connor',
            'email': 'sarah@example.com',
            'subject': 'Tech Collaboration',
            'message': 'Hello Divelyn, love your portfolio! Let us collaborate on a project.',
        }
        response = self.client.post(
            reverse('contact_submit'),
            data=payload,
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
            HTTP_ACCEPT='application/json',
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['status'], 'success')
        self.assertTrue(ContactMessage.objects.filter(email='sarah@example.com').exists())
        saved_msg = ContactMessage.objects.get(email='sarah@example.com')
        self.assertEqual(saved_msg.name, 'Sarah Connor')
        self.assertEqual(saved_msg.subject, 'Tech Collaboration')

    def test_contact_form_validation_failure(self):
        # Invalid email
        payload = {
            'name': '',
            'email': 'not-an-email',
            'subject': '',
            'message': '',
        }
        response = self.client.post(
            reverse('contact_submit'),
            data=payload,
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
            HTTP_ACCEPT='application/json',
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertEqual(data['status'], 'error')
        self.assertIn('name', data['errors'])
        self.assertIn('email', data['errors'])
