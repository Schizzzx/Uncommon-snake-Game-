# Snake Game - Settings Guide / Руководство по настройкам

## English

### New Features Added:

#### Multi-Language Support
- **English** (default)
- **Russian** (Русский)  
- **Latvian** (Latviešu)

#### Settings Menu
Access via the "Settings" button on the main menu.

**Available Settings:**

1. **Language Selection**
   - Choose between English, Russian, and Latvian
   - Interface updates immediately for preview
   - Applied when you click "Apply"

2. **Field Size**
   - **Small**: 800×600 pixels
   - **Medium**: 1000×700 pixels (default)
   - **Large**: 1200×800 pixels
   - *Note: Requires game restart to apply*

3. **Game Speed**
   - **Slow**: Relaxed gameplay
   - **Normal**: Standard speed (default)
   - **Fast**: Quick gameplay
   - **Very Fast**: Challenge mode
   - Affects both snake movement and obstacle movement

#### Settings Persistence
- Settings are automatically saved to `game_settings.json`
- Your preferences are restored when you restart the game

#### How to Use Settings
1. Launch the game
2. Click "Settings" on the main menu
3. Adjust your preferences
4. Click "Apply" to save changes
5. Click "Back" to cancel changes

---

## Русский

### Добавленные возможности:

#### Поддержка нескольких языков
- **Английский** (по умолчанию)
- **Русский**
- **Латышский** (Latviešu)

#### Меню настроек
Доступ через кнопку "Настройки" в главном меню.

**Доступные настройки:**

1. **Выбор языка**
   - Выбор между английским, русским и латышским
   - Интерфейс обновляется мгновенно для предварительного просмотра
   - Применяется при нажатии "Применить"

2. **Размер поля**
   - **Маленькое**: 800×600 пикселей
   - **Среднее**: 1000×700 пикселей (по умолчанию)
   - **Большое**: 1200×800 пикселей
   - *Примечание: Требует перезапуск игры*

3. **Скорость игры**
   - **Медленно**: Расслабленный геймплей
   - **Нормально**: Стандартная скорость (по умолчанию)
   - **Быстро**: Быстрый геймплей
   - **Очень быстро**: Режим вызова
   - Влияет на скорость змейки и движущихся препятствий

#### Сохранение настроек
- Настройки автоматически сохраняются в `game_settings.json`
- Ваши предпочтения восстанавливаются при перезапуске игры

#### Как использовать настройки
1. Запустите игру
2. Нажмите "Настройки" в главном меню
3. Настройте свои предпочтения
4. Нажмите "Применить" для сохранения изменений
5. Нажмите "Назад" для отмены изменений

---

## Latviešu

### Pievienotās funkcijas:

#### Vairāku valodu atbalsts
- **Angļu** (noklusējuma)
- **Krievu** (Русский)
- **Latviešu**

#### Iestatījumu izvēlne
Pieejama caur "Iestatījumi" pogu galvenajā izvēlnē.

**Pieejamie iestatījumi:**

1. **Valodas izvēle**
   - Izvēle starp angļu, krievu un latviešu valodu
   - Interfeiss atjaunojas nekavējoties priekšskatījumam
   - Piemērots, noklikšķinot "Piemērot"

2. **Lauka izmērs**
   - **Mazs**: 800×600 pikseļi
   - **Vidējs**: 1000×700 pikseļi (noklusējuma)
   - **Liels**: 1200×800 pikseļi
   - *Piezīme: Nepieciešams restartēt spēli*

3. **Spēles ātrums**
   - **Lēni**: Mierīga spēle
   - **Normāli**: Standarta ātrums (noklusējuma)
   - **Ātri**: Ātra spēle
   - **Ļoti ātri**: Izaicinājuma režīms
   - Ietekmē gan čūskas, gan šķēršļu kustības ātrumu

#### Iestatījumu saglabāšana
- Iestatījumi automātiski saglabājas `game_settings.json` failā
- Jūsu preferences tiek atjaunotas, restartējot spēli

#### Kā izmantot iestatījumus
1. Palaidiet spēli
2. Noklikšķiniet "Iestatījumi" galvenajā izvēlnē
3. Pielāgojiet savas preferences
4. Noklikšķiniet "Piemērot", lai saglabātu izmaiņas
5. Noklikšķiniet "Atpakaļ", lai atceltu izmaiņas

---

## Technical Notes / Технические заметки / Tehniskie piezīmjumi

### Settings File Format
The settings are stored in JSON format in `game_settings.json`:

```json
{
  "language": "en",
  "field_size": "medium",
  "game_speed": "normal"
}
```

### Default Values
- Language: English
- Field Size: Medium (1000×700)
- Game Speed: Normal (150ms)

### Speed Mapping
- Slow: 200ms
- Normal: 150ms
- Fast: 100ms
- Very Fast: 75ms
