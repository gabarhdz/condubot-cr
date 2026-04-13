import unittest

from app.chatbot import ConduBotCR


class ConduBotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bot = ConduBotCR()

    def test_greeting(self):
        self.assertIn("Hola, soy ConduBot CR", self.bot.greeting())

    def test_pattern_match_with_accents(self):
        response = self.bot.reply("¿Qué significa ALTO?")
        self.assertIn("detener completamente", response)

    def test_fallback(self):
        response = self.bot.reply("explicame sobre semaforos inteligentes")
        self.assertIn("No entendí muy bien", response)

    def test_exit_word(self):
        self.assertTrue(self.bot.should_exit("Adiós"))


if __name__ == "__main__":
    unittest.main()
