import random
import string

class Generator:
    @staticmethod
    def random_digits(length=3):
        return ''.join(random.choices(string.digits, k=length))

    @classmethod
    def generate_email(cls):
        name = "anastasiia"
        surname = "zubar"
        cohort = "58"
        digits = cls.random_digits()
        domain = "yandex.ru"
        return f"{name}_{surname}_{cohort}_{digits}@{domain}"

    @staticmethod
    def generate_password(length=6):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))