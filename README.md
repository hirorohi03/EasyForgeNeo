<p align="center">
🌍
<strong>English</strong> |
<a href="./README_JP.md">日本語</a> |
</p>

---

<div align="center">

 # EasyForgeNeo (for Anima)

A 1-click installer for an Anima image generation environment centered around [Stable Diffusion WebUI Forge - Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo), designed for **Windows** 🔹 Nvidia GPU.

Dedicated to **Mr. Zuntan** ([@Zuntan03](https://github.com/Zuntan03))

</div>

---

`EasyForgeNeo` is a 1-click installer to deploy [Stable Diffusion WebUI Forge - Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) (Forge Neo) on Windows environments equipped with Nvidia GPUs.

No manual setup of Git or Python is required.

It is best understood as the **Forge Neo version** of [EasyReforge](https://github.com/Zuntan03/EasyReforge)—a 1-click installer for [Stable Diffusion WebUI reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) (reForge) developed by Mr. Zuntan ([@Zuntan03](https://github.com/Zuntan03)) —and its fork, my project [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge).

This tool is specifically optimized for image generation using **Anima** ([circlestone-labs/Anima](https://huggingface.co/circlestone-labs/Anima)). It comes pre-packaged with a dedicated downloader for Anima-related models, recommended extensions, optimal initial configurations, and a convenient `styles.csv` file.

Furthermore, it allows you to install [Stable Diffusion WebUI reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) (reForge) within the same installation folder, enabling you to share and manage models and generated images in an integrated manner. It also supports seamlessly adding this tool to an existing environment where my [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge) is already installed.

---

## 📋 Table of Contents

- [Key Features](#-key-features)
- [Components](#-components)
- [Comparison with EasyReforge-Next](#-comparison-with-easyreforge-next)
- [System Requirements](#%EF%B8%8F-system-requirements)
- [Installation](#%EF%B8%8F-installation)
- [How to Launch](#-how-to-launch)
- [Usage](#%EF%B8%8F-usage)
- [How to Update](#-how-to-update)
- [Changelog](#-changelog)
- [Roadmap](#%EF%B8%8F-roadmap)
- [Known Limitations](#%EF%B8%8F-known-limitations)
- [Support & Inquiries](#-support--inquiries)
- [Credits & Acknowledgements](#-credits--acknowledgements)
- [Disclaimer & License](#%EF%B8%8F-disclaimer--license)

## 💕 Key Features

- **1-Click Easy Installation**: Completely automates complex environment setup (such as individual installation of Python/Git and dependency resolution), allowing even beginners to deploy the environment effortlessly.

- **Optimized for Anima Models**:
    - Features a dedicated downloader for Anima-related models, enabling image generation right after setup.
    - Pre-optimized with initial configurations and style presets (`styles.csv`) tailored for Anima generation.

- **Compatibility with EasyReforge-Next**:
    - Allows you to integrate an environment equivalent to my [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge), allowing you to **share models and generated image storage folders**.
    - *Note: It is not compatible with Mr. Zuntan's original [EasyReforge](https://github.com/Zuntan03/EasyReforge).*

- **Flexible Installation Patterns**:
    - You can add **EasyForgeNeo (this tool)** to an existing [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge) environment.
    - Conversely, you can perform a fresh installation of **EasyForgeNeo** first, and then add an environment equivalent to [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge) later.

## **📦 Components**

| **🔧 Component** | **🆕 Version** | **📝 Description** |
| :--- | :--- | :--- |
| [Git](https://git-scm.com/) | 2.56.1 | Installed/updated as needed |
| [Python/CPython](https://www.python.org/) | 3.13.15 | venv version (v3.12.16 used for reForge) |
| [Uv](https://github.com/astral-sh/uv/) | 0.13.10 | Installed/updated as needed |
| [Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) & Extensions | Latest | Can be updated by the user |
| [reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) & Extensions | Latest | Can be updated by the user |
| Anima Models & Download Batch | N/A | Downloader for official and derivative Anima models |
| Custom `styles.csv` | N/A | Style preset collection to support generation in Anima |
| Recommended Settings for Forge Neo | N/A | Optimized initial settings tailored for Anima generation |

## 🔍 Comparison with EasyReforge-Next

### Basic Information

<details>
<summary><b>Click to expand</b></summary>
<div style="padding: 15px; border-radius: 8px; margin-top: 10px;">

The batch files for launching, updating, downloading models, as well as the folder structure, follow the design of [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge).

| Feature / Element | EasyReforge-Next | EasyForgeNeo (This Project) |
| :--- | :--- | :--- |
| **Main WebUI** | [Stable Diffusion WebUI reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) | [Stable Diffusion WebUI Forge - Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) |
| **Sub WebUI** | N/A | [Stable Diffusion WebUI reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) |
| **Supported Models** | SD / SDXL only | **SD / SDXL, Anima, and other models supported by Forge Neo** |
| **Characteristics** | Traditional and stable reForge environment | **Latest Forge Neo base + Anima-specific initial settings & extensions** |

</div>
</details>

### Extensions

<details>
<summary><b>Click to expand</b></summary>
<div style="padding: 15px; border-radius: 8px; margin-top: 10px;">

If there are extensions you need that are not pre-installed in EasyForgeNeo, please find and install them manually, or use EasyReforge-Next.
> - The "N/A" sections don't necessarily mean that there are no extensions compatible with Forge Neo. In some cases, there are multiple candidates, making it impossible to decide which one should be pre-installed in this package.
> - If you're installing them yourself, [Forge Neo Discussion #1128](https://github.com/Haoming02/sd-webui-forge-classic/discussions/1128) might be a helpful reference.

| 🧩 EasyRefoge-Next | 🧩 EasyForgeNeo (This Project) | 📝 Note |
| --- | --- | --- |
| [Aspect Ratio and Resolution Buttons](https://github.com/altoiddealer/--sd-webui-ar-plusplus) | Same as left | Add image aspect ratio selector buttons |
| [Tag Autocomplete](https://github.com/DominikDoom/a1111-sd-webui-tagcomplete) | [TagComplete Neo](https://github.com/eduardoabreu81/sd-webui-tagcomplete-neo) | Autocompletion hints for recognized tags from Booru |
| [Adetailer](https://github.com/Bing-su/adetailer) | [AADetailer Forge Neo](https://github.com/abzaloff/aadetailer-neoforge) | Automatic masking and inpainting |
| [Model Keyword](https://github.com/mix1009/model-keyword) | Same as left | Autofill keyword (trigger words) |
| [reForge-Sigmas\_merge](https://github.com/Panchovix/reForge-Sigmas_merge) | N/A | Merge and customize Sigmas schedules |
| [Dynamic Prompts extension](https://github.com/adieyal/sd-dynamic-prompts) | [Dynamic Prompts extension (Forge Neo Support)](https://github.com/abzaloff/sd-dynamic-prompts) | Random or combinatorial prompt generation with wildcards |
| [Forge Attention Couple](https://github.com/Haoming02/sd-forge-couple) | Same as left | Generate different conditionings at specific regions |
| [Easy Generate Forever](https://github.com/blue-pen5805/sdweb-easy-generate-forever) | [Repeat Generate for NEO](https://github.com/hirorohi03/repeat-generate-4NEO) | Repeat image generation automatically |
| [CD(Color/Detail) Tuner](https://github.com/hako-mikan/sd-webui-cd-tuner) | N/A | Color/Detail control |
| [Cutoff - Cutting Off Prompt Effect](https://github.com/hnmr293/sd-webui-cutoff) | N/A | Limits the tokens' influence scope |
| [Checker of "enable" statuses](https://github.com/shirayu/sd-webui-enable-checker) | N/A | Background coloring to "Enable" buttons |
| [Calibrated Spectrum Adaptive Forecaster](https://github.com/hirorohi03/sd-webui-forge-spectrum) | Same as left | Reduce image generation time |
| [LoRA Block Weight](https://github.com/hako-mikan/sd-webui-lora-block-weight) | N/A | LoRA strength can be set block by block |
| [NegPiP - Negative Prompt in Prompt](https://github.com/hako-mikan/sd-webui-negpip) | Same as left | Negative effects within regular prompts |
| [PNG Info Beautify](https://github.com/bluelovers/sd-webui-pnginfo-beautify) | Same as left | Improve the display of image information |
| [Prompt All-in-One](https://github.com/Physton/sd-webui-prompt-all-in-one) | [Prompt All-in-One NEO](https://github.com/eduardoabreu81/sd-webui-prompt-all-in-one-neo) | Improve the prompt/negative prompt input box |
| [Weight Helper Extension](https://github.com/nihedon/sd-webui-weight-helper) | N/A | Visually adjuster the weights of LoRA |
| [Civitai Helper](https://github.com/zixaphir/Stable-Diffusion-Webui-Civitai-Helper) | [Civitai Helper RED UPDATE](https://github.com/Replactionap/Stable-Diffusion-Webui-Civitai-Helper-RED-UPDATE) | Browse, download, and manage your CivitAI models |
| [Localization ja\_JP](https://github.com/L4Ph/stable-diffusion-webui-localization-ja_JP) | N/A | Localize UI into Japanese |
| [WD14 Tagger](https://github.com/67372a/stable-diffusion-webui-wd14-tagger) | [ScribeNEO](https://github.com/hirorohi03/ScribeNEO) | Prompt engineering (Enhancer, Interrogator, etc.) |
| [TIPO-extension](https://github.com/KohakuBlueleaf/z-tipo-extension) | Same as left | Add character detail and add extra elements tags into the prompt |
| N/A |[SnapRef-Forge-Neo](https://github.com/ArcAnima/SnapRef-Forge-Neo) | Character and Style References |

</div>
</details>

## 🖥️ System Requirements

<details>
<summary><b>Click to expand</b></summary>
<div style="padding: 15px; border-radius: 8px; margin-top: 10px;">

- **Windows PC with an NVIDIA GPU**
    - *Note: While Forge Neo itself supports non-NVIDIA GPUs, this installer package does not support them.*
- **At least 21GB of free storage space**
    - *This is the absolute minimum. You will need significantly more space to add models, extensions, or store large amounts of generated images.*
- **No spaces or special characters in the folder path**
- **NVIDIA Driver version 580 or higher**
- You may need to temporarily disable non-Windows Defender antivirus software (such as Avast), VPNs, or proxies.
- Other requirements comply with the official requirements of [Stable Diffusion WebUI Forge Neo](https://github.com/lllyasviel/stable-diffusion-webui-forge).

</div>
</details>

## 🛠️ Installation

First, right-click and save [EasyForgeNeoInstaller.bat](https://github.com/hirorohi03/EasyForgeNeo/raw/main/EasyForgeNeo/EasyForgeNeoInstaller.bat) to your PC.

Then, proceed with either **Pattern A** or **Pattern B**.

### Pattern A: Fresh Installation (Equivalent environment for EasyReforge-Next can be added later)

1. Place `EasyForgeNeoInstaller.bat` into a shallow path directory inside an **empty folder** (e.g., `C:/EasyForgeNeo/`), and double-click to run it.
2. When prompted: `Download Model etc. Are you sure? [y/n] (default: y)`, press `Enter`.

### Pattern B: Coexistence / Additional Installation with an existing EasyReforge-Next environment

> [!IMPORTANT]
> - Make sure to back up your entire [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge) folder beforehand.
> - If your `Model` folder is too large and you want to save time/space, you can temporarily move the models outside the `EasyReforge-Next` directory during installation. Since `OutputReforge` is a junction link, moving the link itself does nothing-make sure to move the actual contents (like `txt2img-images`) instead.
> - After setup, the environment will run as an integrated EasyReforge-Next equivalent within EasyForgeNeo, rather than standalone. The core reForge system remains unchanged, but the package folder structure and batch files will be restructured.

1. Place `EasyForgeNeoInstaller.bat` into the exact same directory where [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge) is located (the parent directory containing `Download` and `OutputReforge`). Double-click to run it.
2. When prompted: `Download Model etc. Are you sure? [y/n] (default: y)`, press `Enter`.
3. A warning message will appear stating that existing data from [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge) might be deleted or run into unexpected issues. Review the warning carefully and type `YES` to proceed.
    - The installer will automatically detect existing folders (`Model`, `EasyTools`, `EasyReforge`, etc.) and finish setting up the environment with shared storage.

<details>
<summary><b>TIPS (Click to expand)</b></summary>

> - Once you have verified that everything works properly, you can safely delete `EasyReforge.bak` and `EasyTools.bak`.
> - Generated images are stored in the `Images` folder. The existing `OutputReforge` folder remains as a junction link pointing to the same folder; you can delete it if it is no longer needed.
> - The `Sample` folder will not be updated from the existing [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge).

</div>
</details>

### Information Common to Both Pattern A and Pattern B
- **DO NOT** run the installer as an administrator.
- If Windows SmartScreen displays **"Windows protected your PC"**, click **"More info"** and then select **"Run anyway"**.
- **A [Civitai](https://civitai.com/) API Key** is required to download LoRAs for Anima. Please follow the on-screen instructions or search online guidelines to get and enter your key.
    - Even if you do not input an API Key, the base Diffusion models, TE, and VAE for Anima will still be downloaded, allowing you to try basic image generation.
    - While EasyReforge(-Next) allowed setting the Civitai API Key via the Civitai Helper extension post-installation, EasyForgeNeo has changed this method.
    - Conversely, if you enter your Civitai API Key during installation, it will be automatically configured within the CivitAI Browser extension.

<details>
<summary><b>TIPS (Click to expand)</b></summary>

> - If a GeForce RTX 30 series GPU (Ampere architecture, Compute Capability 8.6) or higher is detected, Forge Neo will be automatically configured with `--sage --flash` enabled.
> - Detection may not work correctly in multi-GPU environments (I will consider addressing this if detailed feedback/information is provided).

</div>
</details>

## 🚀 How to Launch

You can launch Forge Neo by running any of the following batch files in the installation directory:
- `ForgeNeo.bat`: Launches Forge Neo with standard settings (no extra launch options).
- `ForgeNeo_Fast.bat`: Launches Forge Neo with optimizations such as `--pin-shared-memory` enabled.

<details>
<summary><b>TIPS (Click to expand)</b></summary>

> - If you are using a GeForce RTX 30 series or higher GPU and wish to launch Forge Neo with `sageattention` and `flashattention` disabled, add `--disable-sage` or `--disable-flash` to your custom launch arguments.

</div>
</details>

To launch reForge (it will run a setup process on the first launch):
- `Reforge.bat`: Launches reForge with standard settings.
- `Reforge_Fast.bat`: Launches reForge with optimizations like `sageattention` enabled. This can reduce image generation time by approximately 10%.

If you want to customize your launch arguments freely, copy either `ForgeNeo_Fast.bat` or `Reforge_Fast.bat` to a new filename and edit its contents. Do not edit the original files directly, as your changes will be overwritten when updating EasyForgeNeo.

<details>
<summary><b>TIPS (Click to expand)</b></summary>

> - Forge Neo and reForge can be run simultaneously. Forge Neo launches on port `7860`, and reForge launches on port `7870` (Please be mindful of your VRAM and system memory usage).

</div>
</details>

## 🖼️ Usage

For basic usage of this package, please refer to [EasyReforge-Next](https://github.com/hirorohi03/EasyReforge/).

I am also adding related articles to [note's Magazine](https://note.com/hirorohi03/m/m32c68e6d9cae) on an ongoing basis.

## 🔁 How to Update

Run `Update.bat` to update all components.
- Updates [EasyTools](https://github.com/Zuntan03/EasyTools) and EasyForgeNeo.
- Updates the Forge Neo core and its extensions.
- Updates the reForge core and its extensions (if reForge is already set up).

### Specifying Versions for Forge Neo Core and reForge Core

<details>
<summary><b>Click to expand</b></summary>

You can pin or unpin specific versions of the Forge Neo core using two batch files.

Specify the version using the Git **commit hash** value of the Forge Neo core.

- `EasyForgeNeo\EasyForgeNeoVersionControl-Enable.bat`
    - Enter the commit hash of the Forge Neo core to pin it (this generates `EasyForgeNeo\ForgeNeo_Version.txt` containing your input).

- `EasyReforge\EasyForgeNeoVersionControl-Disable.bat`
    - Unpins the version specification for the Forge Neo core (deletes `EasyForgeNeo\ForgeNeo_Version.txt`).

To apply the version changes, run `Update.bat`. <BR>
Please copy and paste the **commit hash** from the [Official Forge Neo Commit Logs](https://github.com/Haoming02/sd-webui-forge-classic/commits/neo/) as shown in the image below.<P>

![CommitHash](https://github.com/hirorohi03/EasyReforge/blob/main/Sample/Images_README/commit_hash.png)

The process is identical for pinning/unpinning the reForge core version:
- `EasyForgeNeo\ReforgeVersionControl-Enable.bat`
- `EasyForgeNeo\ReforgeVersionControl-Disable.bat`

</div>
</details>

## 📖 Changelog

### 2026/12/14

- Fix
    - I have implemented a permanent fix for the issue where Forge Neo would fail to start even after deleting `config.json` and `ui-config.json` when the main Forge Neo process began displaying alert messages regarding updates.
-  Update of Download batch
    - Updated the version of `Download\Lora\Anima_SnapRef\Anima_SnapRef.bat`
    - Updated the version of `Download\Lora\Anima_SnapRef\Anima_SnapRef_fp8.bat`

### 2026/12/13

- Fix
    - I have implemented a temporary fix for an issue where the system would fail to start even after deleting `config.json` and `ui-config.json` when the following alert message is displayed by Forge Neo itself. (Set `“PRESET+TORCH215”` as a fixed value for `“VERSION_UID”` in `config.json`)
```log
================================================================================
  ! ALERT !
  You are updating from an older version...
  The recent WebUI update includes breaking changes (e.g. a new Preset system)
  Please perform a clean reinstall!
  Remember to back up the models and outputs!
  (alternatively, delete both the config.json and ui-config.json files)
================================================================================
```

### 2026/12/10

- Update
    - When building the venv, llama-cpp-python will be installed for [TIPO-extension](https://github.com/KohakuBlueleaf/z-tipo-extension).

### 2026/12/9

- Fix
    - If sd-forge-negpip, which was disabled in 2026/11/2 update, remains in the `sd-webui-forge-neo\extensions` folder, it will now be moved to the `sd-webui-forge-neo\extensions-backup` folder. If you no longer need it, please delete using File Explorer.

### 2026/12/2

- Fix
    - Fixed an issue where Python 3.13.15 would fail to install if a version of `uv` lower than 0.12.5 was installed on the system.
        - If the system's `uv` version is lower than 0.13.10, an `uv 0.13.10` environment—including the cache—will be set up in the `EasyTools\uv\env` directory.
- Update
    - Updated the Python version from 3.10.11 to 3.12.16 when creating or rebuilding the venv of reForge.
- Update of Download batch
    - Deleted `Download\DiffusionModels\Anima_Official\anima-preview3-base.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Official\anima-turbo.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`

### 2026/11/28

- Update
    - Updated Portable Git—which is installed during a new installation in environments where Git is not yet installed—to version 2.56.1.

### 2026/11/27

- New
    -  Added SnapRef.
        - Added the [SnapRef-Forge-Neo](https://github.com/ArcAnima/SnapRef-Forge-Neo) extension.
        - Added the SnapRef model download batch `Download/Lora/Anima_SnapRef/Anima_SnapRef.bat`,  `Download/Lora/Anima_SnapRef/Anima_SnapRef_fp8.bat` 
- Changes
    - Changes of Initial Download batch `Download\src\AnimaCommon_Minimum.bat`
        - Added `AnimaSnapRef.bat`
        - Removed `anima-lllite-any-test-like-1-step1000.bat`
        - Removed `anima-lllite-any-test-like-1-step2000.bat`
        - Removed `anima-lllite-inpainting-v1.bat`
        - Removed `AnimaHighres.bat`
- Fix
    - Fixed an issue where `AnimaCommon_Minimum.bat` was not running during updates.
- New Download batch
    - Added the LoRA and VAE download batch for Anima RGBA `Download\Anima_RGBA.bat`
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`

### 2026/11/4

- Changes
    - Updated the BaseModel definition file (`supported_models.py`) of Civitai Helper Browser.

### 2026/11/2

- Changes
    - I changed the [sd-forge-negpip](https://github.com/Haoming02/sd-forge-negpip) extension to [sd-webui-negpip](https://github.com/hako-mikan/sd-webui-negpip).
        - ~If it is already installed, sd-forge-negpip will simply be disabled; it will not be removed. If you no longer need it, please delete the `sd-webui-forge-neo\extensions\sd-forge-negpip` folder using File Explorer.~
    - I set `danbooru_20250919.csv` and `danbooru_translations_jp.csv` from [Danbooru Tag Complete CSV](https://civitai.red/models/2018479?modelVersionId=2284461) as the default.
        - `tac_tagfile` will be added to the `Quicksettings List` in `Settings`.
        - For details, see [“Know-how for tagcomplete (Danbooru tag completion and display in Japanese)”](https://note.com/hirorohi03/n/n4dc0dcc454c3?hl=en).

### 2026/10/23

- Changes
    - Updated the Python version from 3.13.12 to 3.13.15 when creating or rebuilding the venv.
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaCatTower.bat`

### 2026/9/27

- Fix
    - Because there were cases where conflicts occurred during `git pull` operations on the Forge Neo, causing `Update.bat` to fail, I added a fallback process that executes `git reset --hard`. (EasyTools)
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`

### 2026/9/7

- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Official\anima-aesthetic.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Official\anima-turbo.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaYume.bat`

<details>
<summary><b>Old Changelog (Click to expand)</b></summary>
<div style="max-height: 250px; overflow-y: auto; padding: 15px; border-radius: 8px; margin-top: 10px;">

### 2026/8/22

- New
    - Now supports `uv`. This speeds up venv operations such as new installations and extension installations.
        - If `uv` is already installed on the system, it will be used.
        - If `uv` is not installed, it will set up the `uv` environment—including caches—in `EasyTools\uv\env`.
        - It builds a venv using `uv`. If a venv already exists, it does nothing. If you want to rebuild the venv using `uv`, please manually delete `sd-webui-forge-neo\venv` before launching Forge Neo.
        - It sets up and launches Forge Neo with the `--uv` option.

### 2026/8/21

- Changes
    - Since the repository for the ScribeNEO extension was deleted by the developer [SiliconeShojo](https://github.com/SiliconeShojo), I have switched to the [repository](https://github.com/hirorohi03/ScribeNEO) restored by hirorohi03.

### 2026/8/20

- Changes
    - When setting up Forge Neo, changed the options from `--sage --flash --nunchaku` to `--sage --flash` when a GeForce RTX 30 Series or higher GPU is detected.
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\botan_anima.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\hassakuAnima.bat`

 ### 2026/7/31

- Changes
    - Messages and comments have been translated into English, or are now displayed in both English and Japanese.

### 2026/7/27

- New
    - Added `anima_do_reference` to `Settings for img2img` in `Settings`
    - Added `Download\Lora\Anima_Edit\AnimaEdit.bat`
        - For instructions on how to use this LoRA, please see ["How to use Anima-Edit (Cosmos Reference + Edit LoRA) in Forge Neo"](https://note.com/hirorohi03/n/na72233a8d6a4?hl=en)
- Fix
    - Fix the download folder of `Download\Lora\Anima_Boost\AnimaDMD2.bat`
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`

### 2026/7/21

- New
    - Added a process to replace the BaseModel definition file (`supported_models.py`) of Civitai Helper Browser when `EasyForgeNeoInstaller.bat` or `Update.bat` are run.
- New Download batch
    - Added `Download\DiffusionModels\Anima_Official\anima-aesthetic-v1.0.bat`
    - Added `Download\DiffusionModels\Anima_Official\anima-aesthetic-v1.0b.bat`
    - Added `Download\DiffusionModels\Anima_Official\anima-aesthetic-v1.1.bat`
    - Added `Download\DiffusionModels\Anima_Official\anima-turbo-v1.0.bat`
    - Added `aesthetic-v1.1` and `turbo-v1.0` to `Download\src\Anima_Standard.bat`
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\hassakuAnima.bat`
    - Deleted `Download\DiffusionModels\Anima_Official\anima-preview.bat`
    - Deleted `Download\DiffusionModels\Anima_Official\anima-preview2.bat`

### 2026/7/1

- Update
    - Update Ollama version from v0.24.0 to v0.31.1 (EasyTools)
- Fix
    - Fix `Download\src\AnimaCommon_Minimum.bat`
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\botan_anima.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaYume.bat`
    - Updated the version of `Download\ControlNet\Anima\animaTileRepair.bat`

### 2026/6/20

- New Download batch
    - Added `Download\ControlNet\Anima\anima-lllite-regional.bat`
    - Added `Download\ControlNet\Anima\animaTileRepair.bat`
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaYume.bat`

### 2026/6/13

- New
    - Added `Download\ControlNet\Anima`
    - Added `Download\ControlNet\Anima` to `Download\src\AnimaCommon_Minimum.bat`

### 2026/6/12

- Update of Download batch
    - Updated the version of `Download\Lora\Anima_Official\copycat-anima.bat`
    - Updated the version of `Download\Lora\Anima_Official\hassakuAnima.bat`

### 2026/6/8

- Update of Download batch
    - Updated the version of `Download\Lora\Anima_Official\AnimaIka.bat`
    - Updated the version of `Download\Lora\Anima_Official\botan_anima.bat`

### 2026/6/5

- Update of Download batch
    - Updated the version of `Download\Lora\Anima_Official\HakushiMixAnima.bat`
    - Updated the version of `Download\Lora\Anima_Official\WAI-ANIMA.bat`

### 2026/5/31

- Update of Download batch
    - Updated the version of `Download\Lora\Anima_Official\botan_anima.bat` (Renamed from `botan_animaPre.bat`)

### 2026/5/27

- Update of Download batch
    - Updated the version of `Download\Lora\Anima_Official\AnimaTurbo.bat`

### 2026/5/24

- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaIka.bat`

 ### 2026/5/23

- Change
    - I changed the [CivitAI Browser Neo](https://github.com/eduardoabreu81/sd-civitai-browser-neo) extension to [Civitai Helper RED UPDATE](https://github.com/Replactionap/Stable-Diffusion-Webui-Civitai-Helper-RED-UPDATE).
        - If it is already installed, Civitai Browser Neo will not be automatically removed. If you no longer need it, please delete the `sd-webui-forge-neo\extensions\sd-civitai-browser-neo` folder using File Explorer.
        - While Civitai Browser and Civitai Helper can be used together, metadata may be missing in one of them because the filenames (`Model\*\ModelName.json`) are identical but the file formats differ.
        - Before using Civitai Helper to `Scan` and create metadata, please delete the `Model\*\*.json` files created by Civitai Browser in the Explorer.

### 2026/5/22

- New Download batch
    - Added `Download\DiffusionModels\Anima_Custom\hassakuAnima.bat`

### 2026/5/21

- New 
    - Added the Ollama startup batch file `OllamaStart.bat`.
        - If Ollama is already installed on the system, it will be used. (Runs `ollama ps`)
        - If Ollama is not installed, Ollama Portable will be installed in `EasyTools\Ollama\env`.
        - This is intended to be used via [ScribeNEO](https://github.com/SiliconeShojo/ScribeNEO). There is no batch for using it as a chat AI.
    - Added the Ollama LLM/VLM model download batch file `Download\Ollama`.
        - If Ollama is already installed on the system, models will be saved to its designated location. (Default is `C:\Users\Username\.ollama\models`)
        - If Ollama was installed via EasyForgeNeo, models will be saved in `Model\Ollama`.
> [!IMPORTANT]
> - When you run an Ollama-related batch file for the first time, a Windows Firewall permission prompt for `ollama.exe` will appear. This is an "Inbound Rule" that allows `ollama.exe` to download models. If you did not grant permission in this prompt but later decide to allow it, please go to the Windows Defender Firewall settings and allow communication for `ollama.exe`.
- Update of Download batch
    - Updated the version of `Download\DiffusionModels\Anima_Custom\AnimaYume.bat`
    - Updated the version of `Download\DiffusionModels\Anima_Custom\copycat-anima.bat`

### 2026/05/19

- Initial Release.

</div>
</details>

## 🗺️ Roadmap

<details>
<summary><b>Click to expand</b></summary>
<div style="padding: 15px; border-radius: 8px; margin-top: 10px;">

- ~Ollama integration batch file for ScribeNEO~
- ~Download batch file for LLM models~
- ~Translating messages into English~
- Specifying/unpinning Forge Neo versions using Git tags
- ~`uv` package manager support~

</div>
</details>

## ⚠️ Known Limitations

- Download batch errors for models hosted on Civitai
    - You may see `[ERROR]` messages, but this is likely due to Civitai being unstable. If you eventually see `(OK):download completed.`, the download should have been successful.
    - To be safe, please run the same download batch again. If the download failed, it will resume from where it left off; if it was successful, it will finish without downloading anything further.

## 📞 Support & Inquiries

If you have any questions, encounter any bugs, or have any requests regarding this product, please contact me via [Issues](https://github.com/hirorohi03/EasyForgeNeo/issues) whenever possible. For general questions or requests, you're also welcome to use [X](https://x.com/hirorohi003) or the [note Q&A](https://note.com/qa/hirorohi03).
- For issues regarding the core systems of Forge Neo, reForge, extensions, other external software components, or models themselves, please contact their respective upstream developers.
    - While I might answer things I am familiar with, such inquiries will generally be ignored or closed.
    - Conversely, please do not contact other developers regarding problems unique to this installer package.
- Please follow the guidelines below when reporting issues.
    - Please try to determine, as much as possible, whether the issue stems from the packaging specific to this product or from the software itself.
    - Please let us know the environment in which the issue occurred, the actions you took, the symptoms observed, and any error messages displayed.

## 🤝 Credits & Acknowledgements

- **Main WebUI**: [Stable Diffusion WebUI Forge Neo](https://github.com/lllyasviel/stable-diffusion-webui-forge) (and respective extension projects)
- **Sub WebUI**: [Stable Diffusion WebUI reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) (and respective extension projects)
- **Main Model**: [Anima by circlestone-labs](https://huggingface.co/circlestone-labs/Anima)
- **Acknowledgements & Code References**: This project utilizes and references a substantial amount of code from [EasyReforge](https://github.com/Zuntan03/EasyReforge) and [EasyTools](https://github.com/Zuntan03/EasyTools) developed by **Mr. Zuntan** ([@Zuntan03](https://github.com/Zuntan03)). I would like to express my deepest gratitude to him for sharing his wonderful work with the community.
- **Developer**: [hirorohi03](https://github.com/hirorohi03)

## ⚖️ Disclaimer & License

This tool complies with the licenses of each upstream repository and model (e.g., CreativeML Open RAIL-M, MIT License, etc.). Please note that the developer assumes no responsibility for any issues or troubleshooting arising from the use of this tool.
