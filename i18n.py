LANGUAGES = ("ru", "en")
DEFAULT_LANG = "ru"

STRINGS = {
    "title_session": {"ru": "Сессия {date}", "en": "Session {date}"},
    "title_player": {"ru": "👤 {name} · 🕐 {span}", "en": "👤 {name} · 🕐 {span}"},
    "title_player_edit": {"ru": "✏️ Редактирование игрока {name}",
                          "en": "✏️ Editing player {name}"},
    "title_settings": {"ru": "⚙️ Настройки бота и сессии", "en": "⚙️ Bot and session settings"},
    "title_help": {"ru": "❓ Как это работает", "en": "❓ How it works"},
    "title_currency": {"ru": "💱 Валюта", "en": "💱 Currency"},
    "title_pay": {"ru": "💰 {name} · {money}", "en": "💰 {name} · {money}"},
    "title_time": {"ru": "🕐 {name} · {span}", "en": "🕐 {name} · {span}"},

    "hint_debt": {"ru": "Кому должен {name}? Выберите имя и пришлите сумму — "
                        "или сразу ответьте «@маша 20 такси»",
                  "en": "Who does {name} owe? Pick a name and send the amount — "
                        "or reply with “@masha 20 taxi” in one go"},
    "txt_send_debt": {"ru": "Ответьте на сообщение бота суммой, например «20 такси»",
                      "en": "Reply to the bot's message with an amount, e.g. “20 taxi”"},
    "title_debt": {"ru": "💸 {name} — долги", "en": "💸 {name} — debts"},
    "hint_player": {"ru": "Выберите, что изменить для {name}",
                    "en": "Choose what to change for {name}"},
    "hint_time": {"ru": "Укажите время игры для {name} — кнопками или ответом "
                        "на это сообщение",
                  "en": "Set the playing time for {name} — with the buttons, or by "
                        "replying to this message"},
    "hint_pay": {"ru": "Сколько заплатил {name}? Напишите ответом на это сообщение.",
                 "en": "How much did {name} pay? Send it as a reply to this message."},

    "btn_settle": {"ru": "✅ Рассчитать", "en": "✅ Calculate"},
    "btn_settle_waiting": {"ru": "⏳ Рассчитать (ждём данные всех игроков)",
                           "en": "⏳ Calculate (awaiting all player data)"},
    "btn_settings": {"ru": "⚙️ Настройки", "en": "⚙️ Settings"},
    "btn_add_player": {"ru": "＋ Игрок", "en": "＋ Player"},
    "btn_unlock": {"ru": "✏️ Исправить", "en": "✏️ Fix"},
    "btn_rename": {"ru": "✏️ Имя", "en": "✏️ Name"},
    "btn_cancel_edit": {"ru": "↩️ Отмена", "en": "↩️ Cancel"},
    "btn_recalc": {"ru": "✅ Пересчитать", "en": "✅ Recalculate"},
    "btn_recalc_waiting": {"ru": "⏳ Пересчитать (ждём данные)",
                           "en": "⏳ Recalculate (awaiting data)"},
    "btn_yes": {"ru": "Да", "en": "Yes"},
    "btn_no": {"ru": "Отмена", "en": "Cancel"},
    "btn_help": {"ru": "❓ Как это работает", "en": "❓ How it works"},
    "btn_export": {"ru": "⬇️ Скачать таблицу", "en": "⬇️ Download table"},
    "btn_currency": {"ru": "💱 Валюта", "en": "💱 Currency"},
    "btn_debt": {"ru": "Прошлый долг", "en": "Past debt"},
    "txt_debt_generic": {"ru": "долг", "en": "debt"},
    "col_name": {"ru": "имя", "en": "name"},
    "col_from": {"ru": "начал играть", "en": "started"},
    "col_to": {"ru": "закончил играть", "en": "finished"},
    "col_paid": {"ru": "внёс", "en": "paid"},
    "col_share": {"ru": "доля", "en": "share"},
    "col_balance": {"ru": "баланс", "en": "balance"},
    "btn_back": {"ru": "‹ Назад", "en": "‹ Back"},
    "btn_from": {"ru": "✏ Начало {time}", "en": "✏ Start {time}"},
    "btn_to": {"ru": "✏ Конец {time}", "en": "✏ Finish {time}"},
    "btn_remove": {"ru": "🗑 Убрать", "en": "🗑 Remove"},
    "btn_time": {"ru": "🕐 Время", "en": "🕐 Time"},
    "btn_span_add": {"ru": "＋ Окно", "en": "＋ Window"},
    "btn_span_del": {"ru": "🗑 Убрать окно", "en": "🗑 Remove window"},
    "btn_paid": {"ru": "💰 Взнос", "en": "💰 Paid"},
    "btn_clear": {"ru": "Очистить", "en": "Clear"},
    "btn_fit_paid": {"ru": "💰 По взносу", "en": "💰 Match paid"},
    "unit_min": {"ru": "мин", "en": "min"},
    "btn_solo_on": {"ru": "☑ Платит отдельно", "en": "☑ Settles separately"},
    "btn_solo_off": {"ru": "☐ Платит отдельно", "en": "☐ Settles separately"},
    "btn_style_plain": {"ru": "Моно", "en": "Mono"},
    "btn_style_block": {"ru": "Блок", "en": "Block"},
    "lbl_style": {"ru": "Таблицы", "en": "Tables"},
    "btn_round_exact": {"ru": "Точно", "en": "Exact"},
    "btn_round_half": {"ru": "До 0.5", "en": "To 0.5"},
    "btn_round_whole": {"ru": "Целые", "en": "Whole"},
    "btn_lang_ru": {"ru": "🇷🇺 RU", "en": "🇷🇺 RU"},
    "btn_lang_en": {"ru": "🇬🇧 EN", "en": "🇬🇧 EN"},

    "lbl_players": {"ru": "👥 ИГРОКИ", "en": "👥 PLAYERS"},
    "lbl_settle": {"ru": "💳 ПЕРЕВОДЫ", "en": "💳 TRANSFERS"},
    "lbl_subtotal": {"ru": "📊 ИТОГО", "en": "📊 TOTALS"},
    "lbl_debts": {"ru": "💸 ДОЛГИ", "en": "💸 DEBTS"},
    "lbl_owed": {"ru": "💰 К ОПЛАТЕ", "en": "💰 TO PAY"},
    "txt_own_share": {"ru": "Каждый платит свою долю сам — суммы посчитаны "
                            "по цене за час.",
                      "en": "Everyone pays their own share — amounts come from "
                            "the hourly price."},
    "txt_settled": {"ru": "рассчитана", "en": "settled"},
    "txt_stale": {"ru": "⚠️ {head} — исправлена", "en": "⚠️ {head} — corrected"},
    "txt_status_open": {"ru": "открыта {name}", "en": "opened by {name}"},
    "txt_status_open_plain": {"ru": "открыта", "en": "open"},
    "txt_status_closed": {"ru": "закрыта {name}", "en": "closed by {name}"},
    "txt_status_closed_plain": {"ru": "закрыта", "en": "closed"},
    "txt_status_editing": {"ru": "редактируется {name}", "en": "editing by {name}"},
    "txt_locked": {"ru": "Сессия рассчитана — нажмите «Исправить»",
                   "en": "Session is calculated — tap “Fix”"},
    "txt_generated": {"ru": "🤖 Таблица была сгенерирована из переписки, пожалуйста, перепроверьте и отредактируйте.",
                      "en": "🤖 This table was generated from the chat, please check and edit it."},
    "lbl_guesses": {"ru": "Вот мои предположения:", "en": "Here are my guesses:"},
    "lbl_guesses_with": {"ru": "Вот мои предположения с учётом ваших дополнительных инструкций «{comment}»:",
                         "en": "Here are my guesses, taking your extra instructions into account: “{comment}”"},
    "lbl_note_session": {"ru": "Сессия", "en": "Session"},
    "txt_note_date_found": {"ru": "дата {date}, по времени сообщений.", "en": "date {date}, from the message times."},
    "txt_note_date_kept": {"ru": "дату в переписке не нашёл, стоит {date} — поправьте в настройках, если неверно.",
                           "en": "no date in the chat, so it's {date} — change it in Settings if that's wrong."},
    "txt_note_rate_default": {"ru": "Цена стола по умолчанию — {rate}, поправьте в настройках, если неверно.",
                              "en": "Table price is the default {rate}, change it in Settings if that's wrong."},
    "txt_note_rate_found": {"ru": "Цена стола — {rate}, взята из переписки.",
                            "en": "Table price is {rate}, taken from the chat."},
    "txt_note_fitted": {"ru": "Время по оставленным {money}: {span}, до конца сессии — догадка.",
                        "en": "Time from the {money} they left: {span}, up to the session's end — a guess."},
    "txt_chat_reading": {"ru": "🤖 Читаю переписку…", "en": "🤖 Reading the chat…"},
    "txt_chat_failed": {"ru": "Не получилось прочитать переписку. Попробуйте ещё раз или пришлите таблицу.",
                        "en": "Couldn't read the chat. Try again, or send a table."},
    "txt_chat_too_long": {"ru": "Переписка слишком длинная — выберите только сообщения про эту сессию.",
                          "en": "The chat is too long — pick only the messages about this session."},
    "txt_solo_home": {"ru": "<b>Не участвуют в переводах:</b> {names}", "en": "<b>Not in transfers:</b> {names}"},
    "txt_solo_note": {"ru": "{names} — вне переводов.", "en": "{names} — outside transfers."},
    "txt_solo_spread": {"ru": "Разница разошлась поровну между остальными.",
                        "en": "The difference is spread evenly across the rest."},
    "txt_solo_over": {"ru": "переплата {money}", "en": "overpaid {money}"},
    "txt_solo_under": {"ru": "недоплата {money}", "en": "underpaid {money}"},
    "txt_solo_even": {"ru": "в расчёте", "en": "square"},
    "lbl_date": {"ru": "Дата сессии", "en": "Session date"},
    "btn_day_back": {"ru": "−1 день", "en": "−1 day"},
    "btn_day_forward": {"ru": "＋1 день", "en": "＋1 day"},
    "lbl_rate": {"ru": "Цена за час", "en": "Price per hour"},
    "txt_rate": {"ru": "Цена одного стола, из неё считаются доли.",
                 "en": "The price of one table; shares are worked out from it."},
    "txt_date": {"ru": "Только для этой сессии, не сохраняется.",
                 "en": "For this session only, not saved."},
    "lbl_min_transfer": {"ru": "Минимальный перевод", "en": "Minimum transfer"},
    "txt_min_transfer": {"ru": "Сумма к оплате не дробится на переводы меньше этой.",
                         "en": "An amount to pay is never split into transfers smaller than this."},
    "txt_min_button": {"ru": "мин. {money}", "en": "min {money}"},
    "lbl_locale": {"ru": "Язык и валюта", "en": "Language and currency"},
    "lbl_rounding": {"ru": "Округление", "en": "Rounding"},

    "txt_style_plain": {"ru": "Без рамки, сливается с сообщением.",
                        "en": "No frame, blends into the message."},
    "txt_style_block": {"ru": "В рамке с подсветкой, отдельно от текста.",
                        "en": "Framed and tinted, set apart from the text."},
    "txt_round_exact": {"ru": "До копеек.", "en": "Down to the cent."},
    "txt_round_half": {"ru": "Легче читать и переводить, возможна небольшая погрешность.",
                       "en": "Easier to read and to send, may be slightly off."},
    "txt_round_whole": {"ru": "Легче читать и переводить, возможна небольшая погрешность.",
                        "en": "Easier to read and to send, may be slightly off."},
    "txt_rate_line": {"ru": "{rate} {cur}/час", "en": "{rate} {cur} per hour"},
    "txt_rate_button": {"ru": "{rate} {cur}/час", "en": "{rate} {cur}/h"},
    "txt_all_square": {"ru": "Все в расчёте — никто никому не должен.", "en": "All square — nobody owes anything."},
    "txt_confirm_new": {
        "ru": "Сессия уже открыта — {players}, {money}. Закрыть и начать новую?",
        "en": "A session is already open — {players}, {money}. Close it and start a new one?",
    },
    "txt_replaced": {"ru": "⚠️ Сессия заменена", "en": "⚠️ Session replaced"},
    "btn_close_session": {"ru": "🗑 Закрыть сессию", "en": "🗑 Close session"},
    "btn_copy_session": {"ru": "📋 Копировать сессию", "en": "📋 Copy session"},
    "btn_repost": {"ru": "⬇️ Панель вниз", "en": "⬇️ Panel down"},
    "title_copy": {"ru": "📋 Копия сессии", "en": "📋 Session copy"},
    "txt_copy_send": {"ru": "Отправьте эту команду в другом чате — там откроется такая же "
                            "сессия, какой она была сейчас:",
                      "en": "Send this command in another chat to open the same session "
                            "there, as it is right now:"},
    "txt_copy_tap": {"ru": "Нажмите на команду, чтобы скопировать.",
                     "en": "Tap the command to copy it."},
    "btn_close_yes": {"ru": "🗑 Да, закрыть", "en": "🗑 Yes, close"},
    "title_close": {"ru": "🗑 Закрыть сессию?", "en": "🗑 Close the session?"},
    "txt_close_confirm": {
        "ru": "{players}, {money}. Сессия закроется без расчёта: время и взносы удалятся, "
              "а /split начнёт новую.",
        "en": "{players}, {money}. The session closes without settling: times and payments "
              "are deleted, and /split starts a new one.",
    },
    "txt_dropped": {"ru": "🗑 Сессия {date} закрыта {name} без расчёта",
                    "en": "🗑 Session {date} closed by {name} without settling"},
    "txt_send_rename": {"ru": "Ответьте на сообщение бота новым именем",
                        "en": "Reply to the bot's message with the new name"},
    "txt_players_count": {"ru": "{n} {word}", "en": "{n} players"},
    "txt_template_hint": {
        "ru": "Скопируйте таблицу, впишите свои строки и пришлите её ответом "
              "на это сообщение:",
        "en": "Copy the table, fill in your rows and send it back as a reply "
              "to this message:",
    },
    "txt_subtotal_cols": {
        "ru": "имя\tнаиграл(а)\tбаланс",
        "en": "name\tplayed\tbalance",
    },
    "txt_template_cols": {
        "ru": "имя\tвремя\tвзнос",
        "en": "name\ttime\tpaid",
    },
    "txt_sheet_failed": {"ru": "Не удалось прочитать таблицу. Откройте доступ по ссылке "
                               "(«Просмотр» для всех, у кого есть ссылка).",
                         "en": "Couldn't read the sheet. Share it by link "
                               "(anyone with the link can view)."},
    "txt_sheet_empty": {"ru": "В таблице не нашлось строк вида «имя, начало, конец».",
                        "en": "No rows shaped like “name, start, end” in that sheet."},
    "txt_incomplete": {"ru": "Сначала заполните время и взнос: {names}",
                       "en": "Fill in time and paid first: {names}"},
    "txt_waiting": {"ru": "{names} пожалуйста, заполните ваши время и взнос.",
                    "en": "{names} please fill in your time and paid amount."},
    "txt_waiting_hint": {"ru": "(Воспользуйтесь кнопками ниже или ответьте на это сообщение "
                               "командой edit, например <code>/edit 19:00-21:00 32</code>)",
                         "en": "(Use the buttons below, or reply to this message with edit "
                               "command, e.g. <code>/edit 19:00-21:00 32</code>)"},
    "txt_nothing_yet": {"ru": "Пока нечего считать.", "en": "Nothing to split yet."},
    "txt_retry": {"ru": "⚠️ Не понял — ответьте на это сообщение ещё раз.",
                  "en": "⚠️ Didn't catch that — reply to this message again."},
    "txt_send_name": {"ru": "Ответьте на сообщение бота именем или «Имя 19:00-21:00»",
                      "en": "Reply to the bot's message with a name, or “Name 19:00-21:00”"},
    "txt_send_time": {"ru": "Ответьте на сообщение бота временем, например 20:30",
                      "en": "Reply to the bot's message with a time like 20:30"},
    "txt_send_amount": {"ru": "Ответьте на сообщение бота суммой",
                        "en": "Reply to the bot's message with an amount"},
    "txt_send_date": {"ru": "Ответьте на сообщение бота датой, например 20.11.2026",
                      "en": "Reply to the bot's message with a date like 20.11.2026"},
    "txt_send_rate": {"ru": "Ответьте на сообщение бота ценой за час",
                      "en": "Reply to the bot's message with the hourly price"},
    "txt_gone": {"ru": "Эта сессия пропала — отправь /split, чтобы начать новую.",
                 "en": "This session is gone — send /split to start a new one."},

    "help": {
        "ru": (
            "🏓 <b>Как это работает</b>\n\n"
            "Формат для любой команды одинаковый: <code>имя время взнос</code>, именно в этом порядке — "
            "<code>@маша 20:30-22:00 50</code>. Взнос не указан — значит 0.\n\n"
            "<b>Команды</b>\n"
            "<code>/split</code> — новая сессия; можно сразу с именами или взносом: "
            "<code>/split @миша, @маша, @паша 50</code>, а можно вставить после команды таблицу "
            "(каждая строка на игрока в таком же формате — 3 столбца <code>имя время взнос</code>) "
            "или ссылку на Google таблицу.\n\n"
            "<code>/edit @маша 20:00-22:00 50</code> — добавить игрока или поправить его строку; "
            "свою — <code>/edit 20:00-22:00 50</code>, если вы уже в таблице под своим ником.\n\n"
            "🆕 <b>Из переписки:</b> выделите в группе сообщения, где все писали время и взносы, "
            "и просто перешлите их боту в личку — он соберёт таблицу сам с помощью магии LLM ✨\n"
            "К пересылке можно добавить комментарий, например «гость отдал свои 5 лари Маше, еще добавь Лешу 21:00-23:00», — бот все учтёт.\n\n"
            "❗️ В группе <b>бот видит только ответы на свою панель</b> — присылайте всё "
            "ответом на неё.\n\n"
            "<b>Как считается:</b> время делят поровну все, кто играл в этот момент. "
            "Сколько было столов, бот считает сам — по числу игроков в каждый период, "
            "общей сумме взносов и цене за час."
        ),
        "en": (
            "🏓 <b>How it works</b>\n\n"
            "The format is the same for every command: <code>name time paid</code>, in exactly this order — "
            "<code>@masha 20:30-22:00 50</code>. No amount means 0.\n\n"
            "<b>Commands</b>\n"
            "<code>/split</code> — new session; you can start with names or a payment: "
            "<code>/split @misha, @masha, @pasha 50</code>, or paste a table after the command "
            "(a row per player in the same format — 3 columns <code>name time paid</code>) "
            "or a Google Sheets link.\n\n"
            "<code>/edit @masha 20:00-22:00 50</code> — add a player or fix their row; "
            "your own — <code>/edit 20:00-22:00 50</code>, if you're already in the table under your username.\n\n"
            "🆕 <b>From the chat:</b> select the messages in the group where everyone posted their time and payment, "
            "and just forward them to the bot in a private chat — it builds the table itself with LLM magic ✨\n"
            "You can add a comment to the forward, e.g. “the guest gave his 5 to Masha, also add Lyosha 21:00-23:00”, and the bot will take it all into account.\n\n"
            "❗️ In a group <b>the bot only sees replies to its own panel</b> — send everything "
            "as a reply to it.\n\n"
            "<b>How it's counted:</b> everyone playing at a given moment shares that time "
            "equally. The bot works out how many tables there were itself — from the number "
            "of players in each period, the total paid and the hourly price."
        ),
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    entry = STRINGS.get(key)
    if not entry:
        return key
    text = entry.get(lang) or entry[DEFAULT_LANG]
    return text.format(**kwargs) if kwargs else text
