# Home OS card

One dashboard card for Home Assistant with six pages: home, body, sleep, weather, storage and links. Plain JavaScript, no libraries. Names, addresses and sensors come from the dashboard's own settings, so this repository holds code only.

- `dist/home-os-card.js` is the file Home Assistant loads
- `src/home-os-card.js` is the source, and `python3 src/build.py dist/home-os-card.js` puts the font inside it
- `python3 src/check.py` looks for home addresses, keys and names before a commit

## Settings

```yaml
type: custom:home-os-card
look: cobalt-dark
scale: sensor.my_scale_          # start of the scale's sensor names
sleep_hint: Sync your band first
drive: { id: usb_backup, name: USB drive, keep: 200 }
other_drives: [[local, Server disk, Main disk]]
apps: [[Garage, Opens its own app, https://example.com]]
links: [[Movies, [[Player, Watch, https://example.com]]]]
sleep:                           # nightly totals in hours; any may be left out
  asleep: sensor.my_sleep
  deep: sensor.my_deep_sleep
  rem: sensor.my_rem_sleep
  light: sensor.my_light_sleep
  awake: sensor.my_awake_time
whites: { Warm: 2200, Soft: 2700, White: 4000 } # light choices in kelvin; this is the default
entities:
  weather: weather.forecast_home
  lamp: light.my_lamp
  main: light.my_main_light
  scale: sensor.my_scale_weight
  nights: calendar.sleep_timeline
  sizes: todo.storage_sizes
```

The font is Public Sans, under the SIL Open Font License in `src/fonts/OFL.txt`.
