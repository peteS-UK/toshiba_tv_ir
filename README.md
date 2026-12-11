# Toshiba TV (IR) Integration for Home Assistant

A media player to control a Toshiba TV from Home Assistant using infrared. Commands are NEC codes (device 64) for the Toshiba CT-90326 remote, sent through Home Assistant's Core Infrared integration, which must be set up with a compatible emitter integration before installation.

## Installation

Install via [HACS](https://hacs.xyz/) as a custom repository, or copy `custom_components/toshiba_tv_ir` into your Home Assistant `custom_components` folder, then restart Home Assistant.

## Configuration

Go to Settings, Devices & Services, Add Integration, and choose **Toshiba TV (IR)**. Enter a name and select the infrared emitter. The emitter can be changed later from the integration's options.

## Media player

The media player supports:

- Turn on / turn off (both send the remote's single power toggle)
- Volume up / down
- Mute (the remote's mute toggle)

State is assumed, since IR is one-way.

## Service `toshiba_tv_ir.send_command`

Sends any other remote button to the selected media player(s). `command` is one of:

`0`-`9`, `subtitle`, `mute`, `power`, `cyclewindows`, `time`, `info`, `text`, `up`, `down`, `left`, `right`, `ok`, `volumeup`, `volumedown`, `channelup`, `channeldown`, `exit`, `epg`, `red`, `green`, `yellow`, `blue`, `menu`, `back`

```yaml
action: toshiba_tv_ir.send_command
target:
  entity_id: media_player.toshiba_tv
data:
  command: menu
```

Codes come from the [irdb Toshiba CT-90326 list](https://github.com/probonopd/irdb/blob/master/codes/Toshiba/Unknown_CT-90326/64%2C-1.csv); only the `KEY_*` entries are included.