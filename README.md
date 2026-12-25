# CSVExporter 2

An exporter plugin for [Automation: The Car Company Tycoon Game](https://automationgame.com/)
that exports car data to CSV files for use in spreadsheets, analysis tools, and other
external workflows.

This is a heavily reworked edition of the original [Exporter SDK](https://github.com/AutomationStaff/ExporterSDK).

An experimental fork of CSVExporter developed with AI usage is available as [CSVExporter Teal](https://github.com/EndfinityDev/csvExporter-teal). This is a separate project built on top of CSVExporter 2.

---

## Features

- Export any car's data to CSV files
- Combine multiple cars into a single file by reusing the same file name
- Fully customizable via Lua scripts, dataset definitions, and translation files
- Locale-aware formatting (e.g. export decimal numbers with comma separators)
- Custom export parameters that can optionally fetch values from the internet

---

## Usage

1. Once you have a car you're ready to export, open the car export screen in Automation
   and select **CSVExporter 2** from the dropdown in the top-right corner of the screen.
2. Fill out the export parameters to your liking (see [Export Parameters](#export-parameters) below)
   and press **Export**.
3. Find the exported data in the AppData folder (see below). Tip: press the **Open Folder**
   button at the end of the export to quickly open the output location.
4. **Tip:** You can export several cars into one file by using the same file name.

---

## Installation

The `.dll` files are installed into:
`[YOUR STEAM LOCATION]\Steam\steamapps\common\Automation\UE427\AutomationGame\Content\ExportPlugins`. **To uninstall**, simply delete the `csvExporter` `.dll` files from that folder.

Exported files are saved to:
`C:\Users\[USER]\AppData\Local\AutomationGame\CSVExporter 2\Exports`.


Example user files are extracted to:
`C:\Users\[USER]\AppData\Local\AutomationGame\CSVExporter 2\UserFiles`. See these files to learn how to customize CSVExporter.

---

## Export Parameters

| Parameter | Description |
|-----------|-------------|
| **Car Name** | The name of the car displayed in its row in the CSV file. |
| **File Name** | The name of the CSV file the data is exported to. Reuse the same name across multiple cars to export them into one file. |
| **CSV Delimiter** | The character(s) used to separate columns of data in the CSV file. |
| **Lua File** | The name of the Lua code file in the user data folder, executed during export. `.lua` extension is added automatically if omitted. Leave blank to use the default. Multiple names can be given, separated by commas, loaded in order. `*` injects the default file into the order. |
| **Dataset File** | The name of the dataset JSON file that pairs Lua data to CSV columns. `.json` extension added automatically. Leave blank for default. Multiple names comma-separated, loaded in order. `*` injects the default. |
| **Translations File** | The name of the translations JSON file used to convert internal Automation strings into readable versions. `.json` extension added automatically. Leave blank for default. Multiple names comma-separated, loaded in order. `*` injects the default. |
| **Locale** | The system locale used for data and text formatting (e.g. `en-US`, `en-GB`, `ru-RU`). Useful for exporting floating-point numbers with a comma decimal separator when paired with a custom delimiter (`;` recommended). |
| **Require Same Header** | If checked, writing to an existing file with a mismatched header throws an error. Otherwise rows are written even if they don't match the header. |

Additional export parameters can be added with custom user files. These custom parameters
can also fetch their values from the internet if configured to do so — see the example
user files to learn how to set them up.

---

## Links

- [Download page (Releases)](https://github.com/EndfinityDev/csvExporter/releases)
- [Source code](https://github.com/EndfinityDev/csvExporter/)
- [Forum thread](https://discourse.automationgame.com/t/csvexporter-export-your-cars-to-csv-files/42682)

---

## Building from Source

### Prerequisites

- Windows 10/11
- [Microsoft Visual Studio 2022](https://visualstudio.microsoft.com/vs/) with the
  **Desktop development with C++** workload
- **Python** (optional) — only needed to package the installer's distribution archives.
  The build looks for the `py` launcher on `PATH` and skips packaging if it isn't found.

All third-party dependencies are vendored in the repository, so there is nothing to
fetch, install, or configure manually:

| Library | Used for |
|---------|----------|
| [nlohmann/json](https://github.com/nlohmann/json) | JSON parsing — dataset and translation files |
| [OpenSSL](https://www.openssl.org/) | HTTPS support for outbound web requests |
| [richgel999/miniz](https://github.com/richgel999/miniz) | ZIP compression/decompression |
| [yhirose/cpp-httplib](https://github.com/yhirose/cpp-httplib) | HTTP client |

Licenses for each of these are included in their respective `thirdparty/` folder.

The projects do not link against anything outside the repository.

### Clone the repository
```
git clone https://github.com/EndfinityDev/csvExporter.git
cd csvExporter
```

### Open the solution

Open `csvExporter.sln` in Visual Studio 2022. The solution contains two projects:

| Project | Description |
|---------|-------------|
| **csvExporter** | The exporter plugin loaded by Automation |
| **Installer** | Setup program that installs the plugin and its accompanying user assets |

### Choose a configuration and platform

**Configurations**

| Configuration | Description |
|---------------|-------------|
| `Debug` | Build with debug information |
| `Release` | Optimized build |
| `Debug_AlRilma` | `Debug` build for Al-Rilma version of Automation |
| `Release_AlRilma` | `Release` build for Al-Rilma version of Automation |

**Platforms**

| Platform | Notes |
|----------|-------|
| `x64` | Full feature set, including HTTPS and remote version checking |
| `x86` | Built without OpenSSL, so certain web features are unavailable, including remote version checking |

### Optional: enable remote version checking

The repository ships `LocalSecrets.props.example`. To enable the web requests used to
check for newer plugin versions:

1. Copy `LocalSecrets.props.example` to `LocalSecrets.props`
2. Fill in the settings it describes

`LocalSecrets.props` is **not** required — if it is absent the projects build normally,
just without version checking.

### Build

Select **Build → Build Solution** (`Ctrl+Shift+B`).

The only custom build step in the solution belongs to the installer project, and it
invokes one of the Python packaging scripts via `py`. If the `py` launcher isn't on your
`PATH` the step is skipped and the packaged archives are not automatically regenerated in the pre-build step of the installer.

### Deploy a build

The plugin `.dll` is picked up automatically by Automation from its export plugins
folder. Copy the built `.dll` into:
`[YOUR STEAM LOCATION]\Steam\steamapps\common\Automation\UE427\AutomationGame\Content\ExportPlugins`.
Start the game and select **CSVExporter 2** from the dropdown on the car export screen
to confirm it loaded.

---

## License

This project is a derivative of [ExporterSDK](https://github.com/AutomationStaff/ExporterSDK)
by Camshaft Software PTY LTD, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The majority of this codebase has been rewritten or replaced.

See [LICENSE](./LICENSE.txt) for the full license text.
