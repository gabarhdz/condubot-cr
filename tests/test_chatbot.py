import unittest

from app.chatbot import ConduBotCR
from app.matcher import normalize_text, tokenize_text


class ConduBotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bot = ConduBotCR()

    def test_greeting(self):
        self.assertIn("Hola, soy ConduBot CR", self.bot.greeting())

    def test_pattern_match_with_accents(self):
        response = self.bot.reply("¿Qué significa ALTO?")
        self.assertIn("detener completamente", response)

    def test_tokenize_question_removes_noise_words(self):
        tokens = tokenize_text("¿Qué es un paso peatonal?")
        self.assertEqual(tokens, ["paso", "peatonal"])

    def test_question_style_match_for_crosswalk(self):
        response = self.bot.reply("¿Qué es un paso peatonal?")
        self.assertIn("peatones siempre tienen prioridad", response)

    def test_normalization_removes_punctuation(self):
        normalized = normalize_text("¿Qué es un PASO peatonal?")
        self.assertEqual(normalized, "que es un paso peatonal")

    def test_fallback(self):
        response = self.bot.reply("explicame sobre semaforos inteligentes")
        self.assertIn("No entendí muy bien", response)

    def test_exit_word(self):
        self.assertTrue(self.bot.should_exit("Adiós"))


if __name__ == "__main__":
    unittest.main()
