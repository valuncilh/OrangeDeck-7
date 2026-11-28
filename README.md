# OrangeDeck 7 — Retro ARM Terminal

Компактный переносной Linux-компьютер на Orange Pi 3B с сенсорным HDMI-дисплеем 7″. Корпус в ретро-стиле, штатное активное охлаждение, внешний аккумулятор и отдельная Bluetooth-клавиатура. Один внешний кабель питания, два внутренних соединения. **R3 — CAD-прототип, физическая примерка ещё не выполнена.**

![OrangeDeck R3 — сборка](Preview/01_front.png)

## Характеристики

| Параметр | Значение |
|---|---|
| SBC | Orange Pi 3B / RK3566 / ARM64 (CAD V2.1) |
| Дисплей | 7″, 1024 × 600, USB Touch |
| Корпус | 188 × 132 × 57,4 мм, 5 печатных деталей |
| Охлаждение | Штатный алюминиевый радиатор и вентилятор |
| Питание | Внешний UGREEN PB550, USB-C 5 В |
| Управление | Сенсор + внешняя складная Bluetooth-клавиатура |
| Материал корпуса | PETG, кремовый / графитовый |

## Конструкция

![Задняя сторона](Preview/02_back.png)

Надписи ORANGEDECK 7, ARM64, задний шильдик R3 и декоративные полосы углублены на 0,55 мм. Цвет в углублениях на рендерах — вариант ручной окраски после печати, не отдельные детали. Внешние размеры и интерфейсы R2 сохранены.

### Разнесённая сборка (exploded view)

![Разнесённая сборка по модулям](Preview/06_exploded_modules.png)

Рамка → LCD → несущий лоток → Orange Pi с нижней пластиной и охлаждением, два прижима → задний кожух. Радиатор разбирать не требуется. [Подробный разнесённый вид с отдельными компонентами и кабелями](Preview/05_exploded.png).

## Подключение

![Внутренние кабели](Preview/04_wiring.png)

```mermaid
graph LR
  P[UGREEN PB550] -->|USB-C 5 V| O[Orange Pi 3B]
  O -->|HDMI FPC| D[LCD 7 inch]
  O -->|USB TOUCH: 5 V + Data| D
  K[Bluetooth keyboard] -.-> O
```

Вход POWER LCD остаётся свободным. Включение через TOUCH подтверждено владельцем; длительная работа под нагрузкой и ток USB ещё не проверены. Не подавать повышенное PD-напряжение напрямую на SBC.

| Что нужно | Ссылка / параметр |
|---|---|
| Orange Pi 3B | [Плата](https://www.orangepi.net/shop.html?tag=orange-pi-3b) |
| LCD 7″ | [Аналог модуля](https://fzlcddisplay.com/products/hdmi-display-modules/7-inch-hdmi-display-module-1024x600/) |
| Радиатор | [AliExpress](https://aliexpress.ru/item/1005006203577373.html) |
| HDMI FPC | [CYFPV 300 мм](https://www.newegg.com/p/1DG-07AN-000T9) |
| USB TOUCH | [Micro-B, пример углового кабеля](https://fpv-solution.com/product/angled-micro-usb-1-to-usb-a-angled-up/), 300 мм; проверить тип штекера и ток |
| Аккумулятор | [UGREEN PB550](https://www.ugreen.pl/en/products/chargers/powerbank/powerbank-20000mah-ugreen-pb550-usb-usb-c-67w-wbudowany-kabel-szary-186817) |
| Клавиатура | [iClever BK03](https://tech.iclever.com/products/BK03-Bluetooth-Portable-Keyboard) |

[Полная спецификация BOM с альтернативами и размерами штекеров](Docs/BOM.md). Ссылки — кандидаты из R2, совместимость конкретных кабелей пока не подтверждена.

## CAD и сборка

- `CAD/OrangeDeck_R3.step` — готовая сборка для FreeCAD.
- `STL/` — пять печатных деталей в миллиметрах.
- `OrangeDeck_R3.FCMacro` — генератор FCStd; запускается через меню «Макросы».
- `Source/parameters.json`, `Source/geometry.py`, `Source/markings.py` — размеры, геометрия, маркировка.
- `Preview/` — рендеры реальной CAD-геометрии, не фотографии изготовленного устройства.

Открыть STEP: `freecad CAD/OrangeDeck_R3.step`. Для повторной генерации изменить JSON и запустить макрос. Лист Parameters в FCStd информационный. В среде подготовки FreeCAD отсутствует; макрос проверен только синтаксически. Альтернативная воспроизводимая генерация через CadQuery описана в [Docs/BUILD.md](Docs/BUILD.md).

## Статус

CAD-проверки: [validation.json](validation.json). До полной печати проверить реальные размеры LCD/ревизию SBC, штекеры, изгибы кабелей, ток TOUCH и охлаждение. [Сборка и испытания](Docs/ASSEMBLY.md) · [История](CHANGELOG.md) · [Источники и лицензии](THIRD_PARTY.md).

Сторонняя PCB: Rasul Ismailov, CC BY-SA 4.0; производные сборки с этой моделью — на тех же условиях. Лицензия на самостоятельный код и оригинальные детали выбирается владельцем перед публикацией.
