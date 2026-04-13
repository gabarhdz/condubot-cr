# condubot-cr

Chatbot educativo para estudiar conducción en Costa Rica.

## Arquitectura

- `app/config.py`: personalidad, saludo, fallback, despedida y palabras de salida.
- `app/knowledge_base.py`: base de conocimiento por temas.
- `app/matcher.py`: limpieza de texto, tokenización y búsqueda de coincidencias.
- `app/chatbot.py`: clase principal `ConduBotCR`.
- `main.py`: interfaz de consola.
- `tests/test_chatbot.py`: pruebas básicas.

## Ejecutar

```bash
python3 main.py
```

## Probar

```bash
python3 -m unittest discover -s tests -v
```
