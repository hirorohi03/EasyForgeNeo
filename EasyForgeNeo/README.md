 # Overview
- Install
    - EasyForgeNeoInstaller.bat
- Update
    - Update.bat
- Launch
    - ForgeNeo.bat
    - ForgeNeo_Fast.bat

 # Relationships Between BAT Files
```
EasyForgeNeoInstaller.bat ─┐
Update.bat ────────────────┴─ EasyForgeNeo\Setup.bat
                               ├─ ForgeNeo\ForgeNeo.bat
                               ├─ ForgeNeo\ForgeNeoExtension.bat
                               └─ ForgeNeo\ForgeNeoLink.bat
```

```
ForgeNeo_Fast.bat
 └─ ForgeNeo.bat
     └─ ForgeNeo_NoOptions.bat
         └─ sd-webui-forge-neo\webui.bat
```
