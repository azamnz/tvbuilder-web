# TVBuilder-M (форк hoppa1231) — веб-версия

Открыть: https://azatmn.github.io/tvbuilder-web/

Веб-сборка симулятора схем [TVBuilder-M](https://github.com/Andrien777/tvbuilder-m) с изменениями из форка
[hoppa1231/tvbuilder-m](https://github.com/hoppa1231/tvbuilder-m): группы светодиодов и переключателей
настраиваемого размера (`"details": {"size": N}` в файле схемы), мультиплексоры К1533КП11А и К1533КП7.

## Из чего собрано

- Движок (`index.js`, `index.wasm`, `index.side.wasm`, библиотека процессоров) — без изменений
  из веб-версии автора: https://andrien777.github.io (Godot 4.4-beta4).
- `index.pck` — собран из исходников форка, коммит
  [`a777e5b`](https://github.com/hoppa1231/tvbuilder-m/tree/a777e5b), командой
  `godot --headless --export-pack "Web" index.pck` (Godot 4.4-beta4, пресет `Web` из репозитория).

## Локальный запуск

```bash
python3 serve.py
```

Затем открыть http://localhost:8060.

## Лицензия

GPL-3.0, как и у исходного проекта — см. [LICENSE](LICENSE). Исходный код: ссылки выше.
