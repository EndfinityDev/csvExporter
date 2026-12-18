import os
import time
import shutil
import zipfile
import traceback

def main():
    try:
        buildNameAppendix = ""
        print("Select game version to package for:\n1 - Terso and above\n2 - Al-Rilma\n\n")
        while True:
            answer = input()
            answer = answer.strip()
            if answer not in ["1", "2"]:
                print("\nInvalid input\n\n")
                continue
            if answer == "2":
                buildNameAppendix = "_AlRilma"
            break

        cwd = os.getcwd()
        if not os.path.exists(cwd + f"\\Builds\\.Distribution{buildNameAppendix}"):
            os.makedirs(cwd + f"\\Builds\\.Distribution{buildNameAppendix}")
        archive = zipfile.ZipFile(cwd + f"\\Builds\\.Distribution{buildNameAppendix}\\csvExporter2{buildNameAppendix}.zip", mode="w", compression=zipfile.ZIP_DEFLATED)

        archive.write(cwd + f"\\Builds\\Release{buildNameAppendix}\\csvExporter2_x64.dll", "csvExporter2_x64.dll")
        archive.write(cwd + f"\\Builds\\Release{buildNameAppendix}\\csvExporter2_x86.dll", "csvExporter2_x86.dll")
        archive.write(cwd + "\\Docs\\ReadMe.txt", "ReadMe.txt")

        archive.write(cwd + f"\\AutomationExportExample\\Resources\\ExportExample.lua", "AutomationGame\\CSVExporter 2\\UserFiles\\ExportExample.lua")
        archive.write(cwd + f"\\AutomationExportExample\\Resources\\csvExporter_dataset.json", "AutomationGame\\CSVExporter 2\\UserFiles\\DatasetExample.json")
        archive.write(cwd + f"\\AutomationExportExample\\Resources\\csvExporter_translations.json", "AutomationGame\\CSVExporter 2\\UserFiles\\TranslationsExample.json")

        archive.write(cwd + "\\Example_UserFiles\\example_override.lua", "AutomationGame\\CSVExporter 2\\UserFiles\\example_override.lua")
        archive.write(cwd + "\\Example_UserFiles\\example_params.lua", "AutomationGame\\CSVExporter 2\\UserFiles\\example_params.lua")
        archive.write(cwd + "\\Example_UserFiles\\dump_data.lua", "AutomationGame\\CSVExporter 2\\UserFiles\\dump_data.lua")
        archive.write(cwd + "\\Example_UserFiles\\prepended_dataset.json", "AutomationGame\\CSVExporter 2\\UserFiles\\prepended_dataset.json")
        archive.write(cwd + "\\Example_UserFiles\\prepended_translations.json", "AutomationGame\\CSVExporter 2\\UserFiles\\prepended_translations.json")

        archive.write(cwd + "\\Example_UserFiles\\.ExportParams\\example.json", "AutomationGame\\CSVExporter 2\\UserFiles\\.ExportParams\\example.json.example")
        archive.write(cwd + "\\Example_UserFiles\\.ExportParams\\example.jsonc", "AutomationGame\\CSVExporter 2\\UserFiles\\.ExportParams\\example.jsonc.example")
        archive.write(cwd + "\\Example_UserFiles\\.ExportParams\\web_example.json", "AutomationGame\\CSVExporter 2\\UserFiles\\.ExportParams\\web_example.json.example")
        archive.write(cwd + "\\Example_UserFiles\\.ExportParams\\web_schema_example.json", "AutomationGame\\CSVExporter 2\\UserFiles\\.ExportParams\\web_schema_example.json.example")
        archive.write(cwd + "\\Example_UserFiles\\.ExportParams\\imperial.json", "AutomationGame\\CSVExporter 2\\UserFiles\\.ExportParams\\imperial.json")

        archive.close()

        shutil.copy2(cwd + f"\\Builds\\Installer\\Release{buildNameAppendix}\\Installer_x64.exe", cwd + f"\\Builds\\.Distribution{buildNameAppendix}\\CSVExporter2_Installer_x64{buildNameAppendix}.exe")
        shutil.copy2(cwd + f"\\Builds\\Installer\\Release{buildNameAppendix}\\Installer_x86.exe", cwd + f"\\Builds\\.Distribution{buildNameAppendix}\\CSVExporter2_Installer_x86{buildNameAppendix}.exe")
        
        print("Packaging complete")
    except:
        traceback.print_exc()

    time.sleep(3)

if __name__ == "__main__":
    main()
