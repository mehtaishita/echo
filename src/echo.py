class Echo:
    def repeat(self, sound: str) -> str:
        return sound

    def louldy(self, sound: str) -> str:
        return sound.upper()

    def mockingly(self, sound: str) -> str:
        return ''.join([sound[i].lower() if i % 2 == 0 else sound[i].upper() for i in range(len(sound))])

    def zenly(self, sound:str) -> str:
        return ''.join([sound[i] + ' ' for i in range(len(sound))])
