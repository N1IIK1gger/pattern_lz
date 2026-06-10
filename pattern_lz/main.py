from factory_method import RoadLogistics, SeaLogistics
from facade import ComputerFacade
from observer import NewsAgency, Subscriber


print("=== Фабричный метод ===")

road = RoadLogistics()
sea = SeaLogistics()

print(road.plan_delivery())
print(sea.plan_delivery())


print("\n=== Фасад ===")

computer = ComputerFacade()
print(computer.start_computer())


print("\n=== Наблюдатель ===")

agency = NewsAgency()

sub1 = Subscriber("Иван")
sub2 = Subscriber("Мария")

agency.attach(sub1)
agency.attach(sub2)

agency.notify("Вышли новые новости!")