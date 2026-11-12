# Your device from Python: `import cove` (the Cove SDK, built into Cove Python) reads the model,
# battery, network and language, then copies a short summary, shows a banner and taps the device.
# Asks for no permission. The cove-sdk folder next to this one has many more: notifications,
# dialogs, photos, the calendar, location, widgets and Shortcuts.
import platform

import cove

info = cove.device.device_info.get_info()
network = cove.device.network.get_status()
locale = cove.device.locale.get_all()

lines = [f"{info['model']} with {info['systemName']} {info['systemVersion']}"]
if info["batteryLevel"] >= 0:
    lines.append(f"Battery {info['batteryLevel']:.0%}, {info['batteryState']}")
lines.append(f"Screen {info['screenWidth']:.0f} x {info['screenHeight']:.0f} points, "
             f"{'dark' if info['isDarkMode'] else 'light'} mode")
lines.append("Online over " + network["type"] if network["connected"] else "Offline")
lines.append(f"Language {locale['preferredLanguage']}, time zone {locale['timezone']['identifier']}")
lines.append(f"Python {platform.python_version()} running inside Cove")
summary = "\n".join(lines)
print(summary)

cove.copy(text=summary)                     # on the clipboard: paste it anywhere
cove.ui.toast(text="Copied your device summary", style="success")
cove.device.haptics.impact(style="light")   # iPad has no haptics: nothing to feel, no error
print("\nCopied to the clipboard.")
