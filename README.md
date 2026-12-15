# Silver Palace Global · Windows launcher recovery

[Русская инструкция](#ru) · [Python script](recover.py) · Unofficial, tested on one installation

**Use only with a complete, verified Global 1.0.1.0 installation and a missing `SDKGamedata\Version\game.conf.dat`.** Tested with launcher 1.2.8.2345. If you have only partial downloads, stop here. This script cannot repair missing game data.

## What worked

The launcher showed an empty current version even though SilverPalaceClient.exe was present. Using Search Again did not resolve it. Resuming after copying completed .tmp parts into Downloading caused the launcher to overwrite them.

Our package was a 45-volume ZIP64 archive (47,353,025,193 bytes). We checked each volume against its expected MD5, tested the whole archive in 7-Zip from .zip.001 and extracted once. All 2,016 extracted files matched the archive sizes and CRC32 values. These counts describe our package only.

After we created the missing configuration and opened the official launcher, the game client started and the configuration gained empty mainPackageRV and pakRV fields. We did not confirm a complete gameplay session or future updates. The public script reproduced our initial configuration byte for byte.

## Steps

1. Close the game and launcher completely, including the tray. Keep your original archives outside the launcher folder. Back up your game settings. If a download is active or paused, do not resume it to test this fix.
2. Locate the folder containing **SilverPalaceClient.exe**, Engine and SilverPalace. Do not select the launcher version folder or the inner SilverPalace folder.
3. Save [recover.py](recover.py) using GitHub’s **Download raw file** button. Review the script. It uses Python 3.9+ with no extra packages or network requests. Open PowerShell in the folder containing the script.
4. Replace the sample path below with your game directory. Run the preview.

```powershell
$game = 'C:\Program Files\SilverPalaceLauncherGlobal\Silver Palace'
py -3 .\recover.py "$game"
```

5. Check the printed destination. If the preview succeeds, close any remaining launcher processes and run the following in the same window.

```powershell
py -3 .\recover.py "$game" --write
```

6. Open the official launcher. Check the current version and Play button. If necessary use Game Settings → Basic → Search Again and choose SilverPalaceClient.exe. Use the official verification or Quick Fix if available. Check download size before accepting updates. Stop if it proposes a full download.

## Troubleshooting and rollback

- **Already exists** — leave the existing configuration alone. This procedure only covers a missing file.
- **Access denied** — use a Windows account with write access to the game folder. Keep security protections enabled.
- **Unsupported version or missing files** — check the selected folder and original package. Do not edit version markers to force a match.
- **Undo** — close the launcher and game. Move only the game.conf.dat created by this procedure to a backup folder outside the game. Preserve any changes the launcher made. This does not undo separate launcher updates.

## File format

The first line is a compact UTF-8 JSON array with gamePackageVersion, gamePackageEnv, gamePackageRegion, gamePackagePlatform and SilverPalacerPath. The second line contains the lowercase SHA-256 of the first line’s bytes, separated by LF. The checksum covers the configuration alone. The official launcher remains responsible for game verification.

The script checks two executables, both version markers and LaunchEnv.ini. It does not validate all resources. It uses Win64 for this build and writes no game verification results. Keep your generated file private because it contains your local path.

<a id="ru"></a>
## Инструкция на русском

**Для Windows, Silver Palace Global 1.0.1.0 и лаунчера 1.2.8.2345.** Способ помог на одном ПК. Игра должна быть полностью распакована и проверена. Если файл `SDKGamedata\Version\game.conf.dat` уже есть, скрипт остановится.

У нас поле текущей версии было пустым, а повторный поиск EXE не помогал. Лаунчер перезаписывал готовые тома в Downloading. После создания конфигурации клиент запустился без повторной загрузки всего пакета. Прохождение игры и будущие обновления не проверялись.

1. Закрой игру и лаунчер, включая значок в трее. Сохрани резервную копию настроек и архивов вне каталога лаунчера. Не нажимай «Возобновить» для проверки.
2. Если у тебя многотомный ZIP, сначала проверь контрольные суммы всех частей. Открой в 7-Zip первый том .zip.001, проверь весь архив и распакуй один раз. При ошибках остановись.
3. Скачай [recover.py](recover.py) кнопкой **Download raw file**. Нужен Python 3.9 или новее. Дополнительные библиотеки не нужны. Проверь код и открой PowerShell в папке со скриптом.
4. Подставь путь к папке с SilverPalaceClient.exe, Engine и SilverPalace. Сначала выполни проверку без записи.

```powershell
$game = 'C:\Program Files\SilverPalaceLauncherGlobal\Silver Palace'
py -3 .\recover.py "$game"
```

5. Проверь выведенный путь. Если ошибок нет, в том же окне выполни команду создания файла.

```powershell
py -3 .\recover.py "$game" --write
```

6. Открой официальный лаунчер. Проверь версию и кнопку запуска. При необходимости открой «Настройки игры» → «Основные» → «Повторить поиск» и выбери SilverPalaceClient.exe. Если доступно «Быстрое исправление», воспользуйся им. Если предлагается скачать весь пакет, остановись.

Скрипт сверяет версию, окружение и наличие двух EXE. Полную проверку ресурсов выполняет лаунчер. Не меняй маркеры версии вручную. При отказе в доступе нужна учётная запись с правом записи в папку игры.

**Откат.** Закрой игру и лаунчер, перенеси только созданный скриптом game.conf.dat в резервную папку вне игры. Не удаляй каталог SDKGamedata целиком. Не публикуй свой файл, в нём есть локальный путь.

## Credit

Thanks to [u/GodFlower_ for identifying the missing file](https://www.reddit.com/r/SilverPalaceOfficial/comments/1yjyvzd/potential_fix_silver_palace_installation_error_1/). This independent implementation generates the configuration locally. No game files are distributed.
