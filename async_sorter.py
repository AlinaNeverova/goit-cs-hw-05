import argparse
import asyncio
import logging
from aiopath import AsyncPath
from aioshutil import copyfile


# Функція зчитування файлів
async def read_folder(path: AsyncPath, output: AsyncPath) -> None:
    try:
        async for item in path.iterdir():
            if await item.is_dir():
                await read_folder(item, output)  # Рекурсивний виклик
            elif await item.is_file():
                await copy_file(item, output)
    except Exception as e:
        logging.error(f"Помилка читання директорії {path}: {e}")


# Функція копіювання файлів
async def copy_file(file: AsyncPath, output: AsyncPath) -> None:
    try:
        # Якщо немає розширення, то в окрему папку
        extension_name = file.suffix[1:] or "no_extension"
        extension_folder = output / extension_name
        await extension_folder.mkdir(exist_ok=True, parents=True)
        await copyfile(file, extension_folder / file.name)
        logging.info(f"Скопійовано: {file} -> {extension_folder / file.name}")
    except Exception as e:
        logging.error(f"Помилка копіювання файлу {file}: {e}")


if __name__ == "__main__":
    # Налаштування логування
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
        )

    # Парсер аргументів командного рядка
    parser = argparse.ArgumentParser(
        description="Асинхронне сортування файлів за розширенням"
        )
    parser.add_argument("source", help="Шлях до вихідної папки")
    parser.add_argument("output", help="Шлях до папки призначення")
    args = parser.parse_args()

    source = AsyncPath(args.source)
    output = AsyncPath(args.output)

    asyncio.run(read_folder(source, output))
