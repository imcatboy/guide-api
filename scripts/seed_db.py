from __future__ import annotations

import asyncio
import sys

from pathlib import Path

root = Path(__file__).resolve().parent.parent
if str(root) not in sys.path:
    sys.path.insert(0, str(root))

from app.core.abstracts import IBuildingService, IOperationService, IOrganizationService
from app.containers import Container
from app.core import UOWContext
from app.objects import dtos


BUILDINGS = [
    ("ул. Тверская, д. 1", (37.6050, 55.7620)),
    ("ул. Тверская, д. 5", (37.6065, 55.7625)),
    ("ул. Тверская, д. 9", (37.6080, 55.7630)),
    ("пер. Камергерский, д. 2", (37.6100, 55.7615)),
    ("ул. Большая Дмитровка, д. 7", (37.6120, 55.7640)),
]

OPS_TREE = [
    ("Управление и администрирование", 0, None),
    ("Финансы и бухгалтерия", 0, None),
    ("Продажи и маркетинг", 0, None),
    ("HR и персонал", 0, None),
    ("Планирование и стратегия", 1, 0),
    ("Документооборот", 1, 0),
    ("Налоговый учёт", 1, 1),
    ("Расчёт зарплаты", 1, 1),
    ("B2B продажи", 1, 2),
    ("B2C продажи", 1, 2),
    ("Реклама и продвижение", 1, 2),
    ("Подбор персонала", 1, 3),
    ("Обучение сотрудников", 1, 3),
    ("Бюджетирование", 2, 4),
    ("Контроллинг", 2, 4),
    ("НДС и отчётность", 2, 6),
    ("Кадровое делопроизводство", 2, 7),
]

ORGANIZATIONS = [
    ("ООО «СтройИнвест»", ["+7 (495) 111-22-33", "+7 (495) 111-22-34"], 0, [5, 6, 7]),
    ("ИП Иванов П.С.", ["+7 (495) 222-33-44"], 1, [1, 2, 6, 7, 8]),
    ("ООО «ТоргСервис»", ["+7 (495) 333-44-55", "+7 (495) 333-44-56"], 2, [10, 11]),
    ("АО «ФинансГрупп»", ["+7 (495) 444-55-66"], 0, [0, 1, 4]),
    ("ООО «КадрыПлюс»", ["+7 (495) 555-66-77"], 3, [3, 12, 13]),
    ("ООО «МаркетПром»", ["+7 (495) 666-77-88"], 4, [2, 3, 10, 11]),
]


async def seed() -> None:
    building_service: IBuildingService = Container.services.building_service()
    operation_service: IOperationService = Container.services.operation_service()
    organization_service: IOrganizationService = Container.services.organization_service()

    building_ids: list[int] = []

    for address, (lon, lat) in BUILDINGS:
        bid = await building_service.create(address=address, coordinates=(lon, lat))
        building_ids.append(bid)
    
    print(f"Создано зданий: {len(building_ids)}")
    operation_ids: list[int] = []

    for name, _level, parent_idx in OPS_TREE:
        parent_id = operation_ids[parent_idx] if parent_idx is not None else None
        oid = await operation_service.create(name=name, parent_id=parent_id)
        operation_ids.append(oid)
    
    print(f"Создано операций: {len(operation_ids)}")

    for name, phones, building_idx, op_indices in ORGANIZATIONS:
        building_id = building_ids[building_idx]
        op_ids = [operation_ids[j] for j in op_indices]
        dto = dtos.CreateOrganizationDTO(
            name=name,
            phone_numbers=phones,
            building_id=building_id,
            operation_ids=op_ids,
        )
        await organization_service.create(dto)
    
    print(f"Создано организаций: {len(ORGANIZATIONS)}")


async def main() -> None:
    uow = Container.uow()
    async with UOWContext(uow):
        await seed()
        await uow.commit()
    print("Готово.")


if __name__ == "__main__":
    asyncio.run(main())
