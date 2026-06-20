import secrets
import string

class PasswordGenerator:
    """
    Генератор безопасных паролей с использованием криптостойкого модуля secrets.
    Поддерживает три режима: простой, сложный и кастомный.
    """
    
    # Внутренние наборы символов (инкапсуляция)
    _LETTERS = string.ascii_letters          # a-z, A-Z
    _DIGITS = string.digits                  # 0-9
    _SYMBOLS = string.punctuation            # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    
    def __init__(self, default_length=12):
        """
        :param default_length: длина пароля по умолчанию (можно переопределить при вызове)
        """
        self.default_length = default_length

    def simple(self, length=None):
        """
        Генерирует пароль только из букв (верхний и нижний регистр).
        Подходит для тестовых аккаунтов, где не требуют спецсимволов.
        """
        if length is None:
            length = self.default_length
        alphabet = self._LETTERS
        return self._generate(alphabet, length)

    def hard(self, length=None):
        """
        Генерирует надёжный пароль из букв, цифр и спецсимволов.
        Рекомендуется для финансовых и важных сервисов.
        """
        if length is None:
            length = self.default_length
        alphabet = self._LETTERS + self._DIGITS + self._SYMBOLS
        return self._generate(alphabet, length)

    def custom(self, include_digits=True, include_symbols=True, length=None):
        """
        Гибкий метод для собственных требований.
        :param include_digits: включать ли цифры
        :param include_symbols: включать ли спецсимволы
        """
        if length is None:
            length = self.default_length
        alphabet = self._LETTERS
        if include_digits:
            alphabet += self._DIGITS
        if include_symbols:
            alphabet += self._SYMBOLS
        return self._generate(alphabet, length)

    def _generate(self, alphabet, length):
        """
        Приватный метод, выполняющий генерацию пароля.
        Использует secrets.choice для криптографической случайности.
        """
        if not alphabet:
            raise ValueError("Набор символов не может быть пустым")
        return ''.join(secrets.choice(alphabet) for _ in range(length))

# ==================== Пример использования ====================
if __name__ == "__main__":
    # Создаём экземпляр генератора (длина по умолчанию 12)
    generator = PasswordGenerator(default_length=12)

    # Генерируем простой пароль (только буквы)
    pass_simple = generator.simple()
    print(f"Простой пароль: {pass_simple}")

    # Генерируем сложный пароль (буквы + цифры + символы)
    pass_hard = generator.hard(length=16)   # длину можно переопределить
    print(f"Сложный пароль: {pass_hard}")

    # Кастомный пароль: только буквы и цифры (без спецсимволов)
    pass_custom = generator.custom(include_symbols=False, length=10)
    print(f"Кастомный пароль (буквы+цифры): {pass_custom}")

    # Можно также создать наследника для специфических требований
    class FancyPasswordGenerator(PasswordGenerator):
        def no_ambiguous(self, length=None):
            """Пароль без легко путаемых символов: o, O, 0, l, I, 1."""
            safe_letters = 'abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ'
            safe_digits = '23456789'
            safe_symbols = '!@#$%^&*'
            alphabet = safe_letters + safe_digits + safe_symbols
            return self._generate(alphabet, length or self.default_length)

    fancy_gen = FancyPasswordGenerator()
    print(f"Пароль без похожих символов: {fancy_gen.no_ambiguous(14)}")
