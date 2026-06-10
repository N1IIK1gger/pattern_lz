class CPU:
    def start(self):
        return "CPU запущен"


class Memory:
    def load(self):
        return "Память загружена"


class HardDrive:
    def read(self):
        return "Данные считаны с диска"


class ComputerFacade:
    def __init__(self):
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()

    def start_computer(self):
        result = []
        result.append(self.cpu.start())
        result.append(self.memory.load())
        result.append(self.hard_drive.read())
        result.append("Компьютер успешно запущен")
        return "\n".join(result)