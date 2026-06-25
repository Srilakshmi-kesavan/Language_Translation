from googletrans import Translator

translator = Translator()

print("=" * 50)
print("      LANGUAGE TRANSLATION TOOL")
print("=" * 50)

print("\nAvailable Languages:")
print("en - English")
print("ta - Tamil")
print("hi - Hindi")
print("fr - French")
print("es - Spanish")
print("de - German")

text = input("\nEnter text to translate: ")

source_lang = input("Enter source language code: ")
target_lang = input("Enter target language code: ")

try:
    translated = translator.translate(
        text,
        src=source_lang,
        dest=target_lang
    )

    print("\n" + "=" * 50)
    print("TRANSLATION RESULT")
    print("=" * 50)
    print("Original Text   :", text)
    print("Translated Text :", translated.text)
    print("=" * 50)

except Exception as e:
    print("\nError:", e)
    print("Please check language codes and internet connection.")
