import asyncio

from app.seeds.roles import create_roles
from app.seeds.admin import create_admin
from app.seeds.pages import create_pages
from app.seeds.options import create_options


async def run_seeds():
    print("Запуск сидов...")

    print("\n1. Создание ролей...")
    await create_roles()

    print("\n2. Создание администратора...")
    await create_admin()

    print("\n3. Создание страниц...")
    await create_pages()

    print("\n4. Создание настроек...")
    await create_options()

    print("\nВсе сиды успешно выполнены!")


if __name__ == "__main__":
    asyncio.run(run_seeds())
