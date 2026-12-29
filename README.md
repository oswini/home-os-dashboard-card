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
entities:
  weather: weather.forecast_home
  scale: sensor.my_scale_weight
  asleep: sensor.night_asleep
  nights: calendar.sleep_timeline
  sizes: todo.storage_sizes
```

The font is Public Sans, under the SIL Open Font License in `src/fonts/OFL.txt`.
