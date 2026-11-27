import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from utils.genai_client import GenAIRecipeGenerator


class ModelSelectionTests(unittest.TestCase):
    def setUp(self):
        self.generator = GenAIRecipeGenerator.__new__(GenAIRecipeGenerator)
        self.generator.client = Mock()
        self.generator._model_cache = []
        self.generator._model_cache_at = 0
        self.generator._model_index = 0

    def test_old_catalog_does_not_hide_replacement(self):
        self.generator.client.models.list.return_value = [
            SimpleNamespace(name='models/gemini-2.5-flash-lite', supported_actions=['generateContent']),
            SimpleNamespace(name='models/gemini-3.5-flash-lite', supported_actions=['generateContent']),
            SimpleNamespace(name='models/gemini-3.8-flash', supported_actions=['generateContent']),
            SimpleNamespace(name='models/gemini-3.8-flash-tts', supported_actions=['generateContent']),
            SimpleNamespace(name='models/gemini-3.9-flash', supported_actions=['embedContent']),
        ]
        models = self.generator._get_available_models()
        self.assertEqual(models[:2], ['gemini-3.5-flash-lite', 'gemini-3.8-flash'])
        self.assertEqual(len(models), 3)

    def test_discovery_failure_uses_current_replacement(self):
        self.generator.client.models.list.side_effect = RuntimeError('unavailable')
        self.assertEqual(self.generator._get_available_models(), ['gemini-3.5-flash-lite'])

    def test_failover_retains_working_model(self):
        self.generator._get_available_models = lambda: ['first', 'second', 'third']
        request = Mock(side_effect=[RuntimeError('404'), 'recipe'])
        self.assertEqual(self.generator._request_with_failover(request, str), 'recipe')
        self.assertEqual(request.call_count, 2)
        request = Mock(return_value='recipe')
        self.generator._request_with_failover(request, str)
        request.assert_called_once_with('second')


if __name__ == '__main__':
    unittest.main()
