import unittest
import os
import json
from quote_manager import Quote, QuoteManager

class TestQuoteManager(unittest.TestCase):
    def setUp(self):
        self.test_history = "test_history.json"
        self.test_predefined = "predefined.json"
        # сохраним оригинальные файлы, если есть
        self.quotes = [Quote("Test text", "Test author", "test")]
        self.manager = QuoteManager(predefined_quotes=self.quotes, history_file=self.test_history)

    def tearDown(self):
        if os.path.exists(self.test_history):
            os.remove(self.test_history)
        if os.path.exists(self.test_predefined):
            os.remove(self.test_predefined)

    def test_get_random_quote_adds_to_history(self):
        quote = self.manager.get_random_quote()
        self.assertEqual(len(self.manager.history), 1)
        self.assertEqual(quote.text, "Test text")

    def test_add_quote_valid(self):
        result = self.manager.add_quote("New", "New Author", "new topic")
        self.assertTrue(result)
        self.assertEqual(len(self.manager.predefined_quotes), 2)

    def test_add_quote_invalid_empty(self):
        result = self.manager.add_quote("", "Author", "topic")
        self.assertFalse(result)
        result = self.manager.add_quote("Text", "", "topic")
        self.assertFalse(result)
        result = self.manager.add_quote("Text", "Author", "")
        self.assertFalse(result)

    def test_filter_history(self):
        q1 = Quote("A", "Author1", "work")
        q2 = Quote("B", "Author2", "life")
        self.manager.history = [q1, q2]
        filtered = self.manager.get_filtered_history(author_filter="Author1")
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].author, "Author1")
        filtered = self.manager.get_filtered_history(topic_filter="life")
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].topic, "life")

    def test_save_and_load_history(self):
        q = Quote("Save me", "Save author", "save")
        self.manager.history = [q]
        self.manager.save_history()
        new_manager = QuoteManager(predefined_quotes=[], history_file=self.test_history)
        new_manager.load_history()
        self.assertEqual(len(new_manager.history), 1)
        self.assertEqual(new_manager.history[0].text, "Save me")