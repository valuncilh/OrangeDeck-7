# BOM — OrangeDeck R3

Ссылки проверены на уровне карточек товаров и производителей; точные размеры и наличие у конкретного продавца не гарантированы. Не все примеры подходят по ориентации или размеру штекера: сверять с CAD до заказа. Цена и доставка зависят от страны.

## Имеющиеся компоненты

| ID | Кол-во | Компонент | Ссылка / источник |
|---|---:|---|---|
| U1 | 1 | Orange Pi 3B, RK3566 | [Магазин OrangePi.net](https://www.orangepi.net/shop.html?tag=orange-pi-3b); [STEP V2.1](https://www.printables.com/model/1691334-orange-pi-3b-v21-case) |
| U2 | 1 | 7-inch HDMI LCD 1024×600, USB Touch, 5 V / 0,8 A, RTD2662 | [Модуль близких размеров Fuzheng](https://fzlcddisplay.com/products/hdmi-display-modules/7-inch-hdmi-display-module-1024x600/) — точная ревизия не подтверждена |
| HS1 | 1 | Алюминиевый радиатор, нижняя пластина, вентилятор | [AliExpress — ссылка владельца](https://aliexpress.ru/item/1005006203577373.html) |
| BAT1 | 1 | UGREEN PB550 85166B, 20 000 мА·ч, 67 Вт, 139 × 80 × 27 мм, 400 г | [UGREEN PL](https://www.ugreen.pl/en/products/chargers/powerbank/powerbank-20000mah-ugreen-pb550-usb-usb-c-67w-wbudowany-kabel-szary-186817) |

## Кабели, которые нужно подобрать

| ID | Кол-во | Требование | Примеры и поиск |
|---|---:|---|---|
| W1 | 1 | HDMI Type-A male ↔ Type-A male, FPC/FFC 300 мм, два угловых низкопрофильных адаптера | [CYFPV 30 cm, Newegg](https://www.newegg.com/p/1DG-07AN-000T9), [eBay — варианты](https://www.ebay.com/itm/134050572060), [AliExpress поиск](https://www.aliexpress.com/wholesale?SearchText=CYFPV+HDMI+type+A+dual+90+degree+FPC+30cm) |
| W2 | 1 | USB-A male ↔ фактический USB-B TOUCH male, 300 мм, 5 V + D+/D− + GND, желательно 24 AWG по питанию, два низкопрофильных угловых штекера | **Если Micro-B:** [FPV USB-A UP ↔ Micro-B 1](https://fpv-solution.com/product/angled-micro-usb-1-to-usb-a-angled-up/), [вариант DOWN](https://fpv-solution.com/product/angled-micro-usb-1-to-angled-usb-a-down/), [StarTech UUSBHAUB1RA 24/30 AWG, прямой USB-A — образец для стенда, не гарантирована посадка](https://www.startech.com/en-us/cables/uusbhaub1ra). **Если Mini-B:** [L-com CAA-90RMB5-03M, прямой USB-A — стендовый](https://www.digikey.co.uk/en/products/detail/l-com/CAA-90RMB5-03M/21289751), [AliExpress поиск Mini-B](https://www.aliexpress.com/wholesale?SearchText=USB+A+mini+B+dual+right+angle+30cm+data+cable) |
| W3 | 1 | USB-C male ↔ USB-C male, 3 А, 0,5–1 м | Встроенный кабель PB550 или [UGREEN 60W 0,5/1 м](https://eu.ugreen.com/en-nl/products/ugreen-usb-c-to-usb-c-cable-60w) |
| K1 | 1 | Складная Bluetooth-клавиатура | [iClever BK03](https://tech.iclever.com/products/BK03-Bluetooth-Portable-Keyboard), компактная QWERTY; при длительном кодинге можно выбрать полноразмерную складную клавиатуру отдельно |

**W2 особенно важен:** сверхтонкий сигнальный FPC может плохо переносить 0,8 А. Уточнить у продавца допустимый ток и проверить падение напряжения под нагрузкой. Не использовать зарядный кабель без данных, OTG-переходник USB-A female или широкий USB 3.0 Micro-B 10-pin вместо обычного Micro-B 5-pin. Если разъём TOUCH фактически Mini-B, купить Mini-B, не Micro-B.

### Габаритные ограничения адаптеров R3

| Место | Максимальный объём, мм (X × Y × Z) | Направление подключения в CAD |
|---|---|---|
| HDMI LCD | 14 × 15 × 7 | вход со стороны −X; кабель назад (+Z) |
| TOUCH LCD | 14 × 10 × 6 | −X; кабель +Z |
| HDMI SBC | 16 × 12 × 7 | −Y; кабель +Z |
| USB-A SBC | 14 × 12 × 8 | +X; кабель +Z |

Это размеры свободных проектных объёмов за плоскостью гнезда, не габарит всего разъёма с вставленной частью. Ширина условной HDMI трассы 11 мм, толщина 1,4 мм; TOUCH 4 × 3 мм. Конкретный шлейф и выходные направления проверить. Для разных FPV-комплектов буквенные обозначения A1/A2/A3 различаются. Не заказывать по букве без фото/чертежа со стороны контактов. Указанный CYFPV — кандидат; соответствие направлений и размеров не доказано.

## Механика

- PETG кремовый и графитовый, 5 деталей STL.
- 4 штатных винта дисплея (уточнить резьбу стойки, не по диаметру отверстия).
- 4 винта M3 для передней рамки, ориентировочно 8 мм; 4 M3 для прижимов, 6–8 мм; 4 винта M3 для задней крышки, ориентировочно 35 мм, головка ≤6,3 мм, высота ≤1,8 мм. Длины подбирать после примерки, исключить касание PCB.
- 4 термовставки M3 для задней крышки (посадочные отверстия Ø4, проверять по конкретной вставке), мягкие прокладки прижимов 0,2–0,4 мм при необходимости.
- Полиимидная лента или тонкие съёмные фиксаторы кабелей; резиновые ножки по желанию. [Поиск крепежа и вставок](https://www.aliexpress.com/wholesale?SearchText=M3+heat+set+inserts+low+profile+screws).

Внешний аккумулятор и клавиатура не требуют корпусирования. Отдельный кабель LCD POWER, BMS, DC-DC и PD-триггер в базовом BOM R3 отсутствуют.
