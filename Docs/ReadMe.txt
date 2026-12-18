The .dll files are installed into:
"[YOUR STEAM LOCATION]\Steam\steamapps\common\Automation\UE427\AutomationGame\Content\ExportPlugins".
If you wish to uninstall the exporter - delete the csvExporter .dll files from this folder.

Exported files are saved to:
"C:\Users\[USER]\AppData\Local\AutomationGame\CSVExporter 2\Exports".

Example user files (AutomationGame folder in manual installation archive) are extracted to:
"C:\Users\[USER]\AppData\Local\AutomationGame\CSVExporter 2\UserFiles".
See these files to learn how to customize CSVExporter.

To run the exporter, open the car export screen in Automation and select CSVExporter in the dropdown in the top right corner of the screen.
Adjust the export settings to your needs and press the export button. 
You may press the "Open Folder" button at the end of the export process to quickly open the output location.

Exporter parameters:
- Car Name: The name of the car displayed in its row in the CSV file;
- File Name: The name of the CSV file the data will be exported to. You can use the same name across multiple cars to export them into one file;
- CSV Delimiter: The character(s) used to separate columns of data in the CSV file;
- Lua File: The name of the Lua code file in the CSVExporter 2 user data folder. A .lua extension is added automatically if one is not provided. The default file is used if left blank. Multiple files names can be provided separated by commas, they will be loaded in the provided order. "*" can be used to inject the default file into the order;
- Dataset File: The name of the dataset JSON file in the CSVExporter 2 user data folder. A .json extension is added automatically if one is not provided. The default file is used if left blank. The default file is used if left blank. Multiple files names can be provided separated by commas, they will be loaded in the provided order. "*" can be used to inject the default file into the order;
- Translations File: The name of the translations JSON file in the CSVExporter 2 user data folder. A .json extension is added automatically if one is not provided. The default file is used if left blank. The default file is used if left blank. Multiple files names can be provided separated by commas, they will be loaded in the provided order. "*" can be used to inject the default file into the order;
- Locale: The system locale to use for data and text formatting. Can be used along with a custom delimiter to export decimal point numbers with commas as delimiters. Examples: en-US, en-GB, ru-RU;
- Require Same Header: If checked, when writing to an existing file with a mismatched header the exporter will throw an error. Otherwise it will write rows even if they don't match the header;
Additional export parameters can be added with custom user files. These custom parameters can also fetch their values from the internet if configured to do so. See example user files to learn how to set them up.