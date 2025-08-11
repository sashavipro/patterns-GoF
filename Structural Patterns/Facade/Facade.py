#system
class DVDPlayer:
    def on(self):
        print("DVD-плеер включен")

    def play(self, movie):
        print(f"Воспроизведение фильма: {movie}")

class Projector:
    def on(self):
        print("Проектор включен")

    def wide_screen_mode(self):
        print("Проектор в широкоформатном режиме")

class SoundSystem:
    def on(self):
        print("Аудиосистема включена")

    def set_volume(self, level):
        print(f"Громкость установлена на {level}")

#facede
class HomeTheaterFacade:
    def __init__(self, dvd: DVDPlayer, projector: Projector, sound: SoundSystem):
        self.dvd = dvd
        self.projector = projector
        self.sound = sound

    def watch_movie(self, movie):
        print("Подготовка к просмотру...")
        self.projector.on()
        self.projector.wide_screen_mode()
        self.sound.on()
        self.sound.set_volume(10)
        self.dvd.on()
        self.dvd.play(movie)
        print("Приятного просмотра!")

if __name__ == "__main__":
    dvd = DVDPlayer()
    projector = Projector()
    sound = SoundSystem()

    home_theater = HomeTheaterFacade(dvd, projector, sound)
    home_theater.watch_movie("Властелин колец")