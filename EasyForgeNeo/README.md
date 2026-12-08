 # Relationships Between BAT Files
- Install
    - EasyForgeNeoInstaller.bat
- Update
    - Update.bat
```
EasyForgeNeoInstaller.bat ─┐
Update.bat ────────────────┴─ EasyForgeNeo\Setup.bat
                               ├─ ForgeNeo\ForgeNeo.bat
                               ├─ ForgeNeo\ForgeNeoExtension.bat
                               └─ ForgeNeo\ForgeNeoLink.bat
```
- Launch
    - ForgeNeo.bat
    - ForgeNeo_Fast.bat
```
ForgeNeo_Fast.bat
 └─ ForgeNeo.bat
     └─ ForgeNeo_NoOptions.bat
         ├─ Update.bat (if not exist venv)
         ├─ EasyForgeNeo\ForgeNeo\ForgeNeoConfig.bat
         ├─ EasyForgeNeo\ForgeNeo\ForgeNeoUiConfig.bat
         └─ sd-webui-forge-neo\webui.bat
```
