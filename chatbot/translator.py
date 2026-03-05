from deep_translator import GoogleTranslator

def translate_answer(answer, target_language):
    if target_language.lower() != "english":
        return GoogleTranslator(source="auto", target=target_language.lower()).translate(answer)
    return answer
