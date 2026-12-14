import unittest
from src.client import Client

class TestClient(unittest.TestCase):
    def test_creation_client(self):
        client = Client(1, "Moundir", "moundir@exemple.com")
        self.assertEqual(client.id_client, 1)
        self.assertEqual(client.nom, "Moundir")
        self.assertEqual(client.email, "moundir@exemple.com")
        self.assertIsNone(client.article_achete)

if __name__ == "__main__":
    unittest.main()
