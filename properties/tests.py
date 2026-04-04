from django.test import TestCase, Client
from django.urls import reverse
from .models import Property

class PropertyListTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.property = Property.objects.create(title="Test Property", price=100.00, description="Test Desc")

    def test_property_list_accessibility(self):
        response = self.client.get(reverse('property_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'aria-label="Delete Test Property"')
        self.assertContains(response, 'title="Delete Test Property"')

    def test_property_list_empty_state(self):
        Property.objects.all().delete()
        response = self.client.get(reverse('property_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            '<div class="property-card">\n                <p>No properties found.</p>\n            </div>',
            html=True
        )
