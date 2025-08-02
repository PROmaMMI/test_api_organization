from app.database.sync_db import SessionLocal
from app.database.models import Activity, Building, Organization, Phone

def seed():
    with SessionLocal() as session:
        # 1. Категории деятельности (иерархия)
        food = Activity(name="Продукты питания", parent_id=None)
        services = Activity(name="Услуги", parent_id=None)
        tech = Activity(name="Техника", parent_id=None)
        session.add_all([food, services, tech])
        session.commit()
        session.refresh(food)
        session.refresh(services)
        session.refresh(tech)

        dairy = Activity(name="Молочная продукция", parent_id=food.id)
        meat = Activity(name="Мясная продукция", parent_id=food.id)
        bakery = Activity(name="Хлебобулочные изделия", parent_id=food.id)
        cleaning = Activity(name="Клининговые услуги", parent_id=services.id)
        repair = Activity(name="Ремонт техники", parent_id=services.id)
        computers = Activity(name="Компьютеры", parent_id=tech.id)
        phones = Activity(name="Смартфоны", parent_id=tech.id)
        session.add_all([dairy, meat, bakery, cleaning, repair, computers, phones])
        session.commit()
        session.refresh(dairy)
        session.refresh(meat)
        session.refresh(bakery)
        session.refresh(cleaning)
        session.refresh(repair)
        session.refresh(computers)
        session.refresh(phones)

        # 2. Здания
        building1 = Building(address="ул. Примерная, 1", latitude=55.7558, longitude=37.6176)
        building2 = Building(address="пр. Победы, 10", latitude=59.9343, longitude=30.3351)
        building3 = Building(address="ул. Центральная, 5", latitude=56.8389, longitude=60.6057)
        building4 = Building(address="ул. Ленина, 100", latitude=43.1056, longitude=131.8735)
        session.add_all([building1, building2, building3, building4])
        session.commit()
        session.refresh(building1)
        session.refresh(building2)
        session.refresh(building3)
        session.refresh(building4)

        # 3. Организации
        org1 = Organization(name="ООО Молоко", building_id=building1.id)
        org2 = Organization(name="ИП Пекарь", building_id=building2.id)
        org3 = Organization(name="ЗАО Мясокомбинат", building_id=building3.id)
        org4 = Organization(name="Чисто-Сервис", building_id=building4.id)
        org5 = Organization(name="Ремонт-Техно", building_id=building4.id)
        org6 = Organization(name="Компьютерный Мир", building_id=building1.id)
        org7 = Organization(name="Мобайл-Сити", building_id=building2.id)
        session.add_all([org1, org2, org3, org4, org5, org6, org7])
        session.commit()
        session.refresh(org1)
        session.refresh(org2)
        session.refresh(org3)
        session.refresh(org4)
        session.refresh(org5)
        session.refresh(org6)
        session.refresh(org7)

        # 4. Телефоны организаций
        session.add_all([
            Phone(number="+7 495 123-45-67", organization_id=org1.id),
            Phone(number="+7 812 234-56-78", organization_id=org2.id),
            Phone(number="+7 343 111-22-33", organization_id=org3.id),
            Phone(number="+7 423 444-55-66", organization_id=org4.id),
            Phone(number="+7 423 777-88-99", organization_id=org5.id),
            Phone(number="+7 495 555-66-77", organization_id=org6.id),
            Phone(number="+7 812 999-00-11", organization_id=org7.id),
            Phone(number="+7 495 222-33-44", organization_id=org1.id),
        ])
        session.commit()

        # 5. Связи организация <-> деятельность (many-to-many)
        org1.activities = [dairy, food]
        org2.activities = [bakery, food]
        org3.activities = [meat, food]
        org4.activities = [cleaning]
        org5.activities = [repair]
        org6.activities = [computers, tech]
        org7.activities = [phones, tech]
        session.commit()

        print("Тестовые значения успешно добавлены.")

if __name__ == "__main__":
    seed()