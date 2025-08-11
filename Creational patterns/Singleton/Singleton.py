import threading

class Singleton:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._lock:  # только один поток сможет выполнить этот блок одновременно
                if cls._instance is None:  # Double-checked locking
                    cls._instance = super().__new__(cls)
        return cls._instance

#naive singleton
# obj1 = Singleton()
# obj2 = Singleton()
#
# print(obj1 is obj2)



#test thread safe singleton
def create_singleton():
    obj = Singleton()
    print(f"Создан объект с id: {id(obj)}")

threads = [threading.Thread(target=create_singleton) for _ in range(5)]

for t in threads:
    t.start()
for t in threads:
    t.join()