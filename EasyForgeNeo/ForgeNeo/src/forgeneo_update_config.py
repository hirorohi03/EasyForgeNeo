import json
import os
import sys
from datetime import datetime


class ForgeNeoConfig:
    DEBUG_MODE = False

    def __init__(self, cfg_path):
        self.updaters = {
            "0.0.0": self.update_0_0_0,
            "0.1.0": self.update_0_1_0,
            "0.1.1": self.update_0_1_1,
            "0.1.2": self.update_0_1_2,
            "0.1.3": self.update_0_1_3,
            "0.1.4": self.update_0_1_4,
            "0.1.5": self.update_0_1_5,
            "0.1.6": self.update_0_1_6,
        }
        self.styles_csv_path = os.path.join(os.path.dirname(cfg_path), "styles.csv")

        if not os.path.exists(cfg_path):
            version_uid = self.read_version_uid("modules/launch_utils.py")
            if not version_uid:
                version_uid = "PRESET+TORCH215"

            with open(cfg_path, "w", encoding="utf-8") as f:  # Non-BOM
                json.dump(
                    {  # Workaround for using InfiniteImageBrowsing before "Apply settings" in the WebUI
                        "VERSION_UID": version_uid,
                        "outdir_samples": "",
                        "outdir_txt2img_samples": "output\\txt2img-images",
                        "outdir_img2img_samples": "output\\img2img-images",
                        "outdir_extras_samples": "output\\extras-images",
                        "outdir_grids": "",
                        "outdir_txt2img_grids": "output\\txt2img-grids",
                        "outdir_img2img_grids": "output\\img2img-grids",
                        "outdir_save": "output\\images",
                        "outdir_init_images": "output\\init-images",
                    },
                    f,
                )

        with open(cfg_path, "r+", encoding="utf-8") as f:
            cfg = json.load(f)
            if "easy_forge_neo_config_version" not in cfg:
                cfg["easy_forge_neo_config_version"] = "0.0.0"

            if self.DEBUG_MODE:
                cfg["easy_forge_neo_config_version"] = "0.0.0"

            if self.update(cfg):
                f.seek(0)
                json.dump(cfg, f, indent=4)
                f.truncate()

    def backup_styles_csv(self):
        if os.path.exists(self.styles_csv_path):
            styles_path, ext = os.path.splitext(self.styles_csv_path)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M_%S%f")
            os.rename(self.styles_csv_path, f"{styles_path}_{timestamp}{ext}")

    def read_version_uid(self, file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()

                if line.startswith("VERSION_UID:") and "=" in line:
                    value = line.split("=", 1)[1].strip()

                    if (
                        len(value) >= 2
                        and value[0] == value[-1]
                        and value[0] in ("'", '"')
                    ):
                        return value[1:-1]

        return ""

    def update(self, cfg):
        version = cfg["easy_forge_neo_config_version"]
        if version not in self.updaters:
            return False
        self.updaters[version](cfg)
        self.update(cfg)
        return True

    def update_0_0_0(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.0"

#        cfg["VERSION_UID"] = "PRESET+TORCH215"
        cfg["forge_preset"] = "anima"
        cfg["forge_checkpoint_anima"] = "unet\\Anima_Official\\anima-base-v1.0.safetensors"
        cfg["sd_model_checkpoint"] = "unet\\Anima_Official\\anima-base-v1.0.safetensors"

        anima_model_path = os.path.abspath(__file__)
        for _ in range(4):
            anima_model_path = os.path.dirname(anima_model_path)
        cfg["forge_additional_modules_anima"] = [
            anima_model_path + "\\sd-webui-forge-neo\\models\\VAE\\qwen_image_vae.safetensors",
            anima_model_path + "\\sd-webui-forge-neo\\models\\text_encoder\\qwen_3_06b_base.safetensors"
        ]
        cfg["forge_additional_modules"] = [
            anima_model_path + "\\sd-webui-forge-neo\\models\\VAE\\qwen_image_vae.safetensors",
            anima_model_path + "\\sd-webui-forge-neo\\models\\text_encoder\\qwen_3_06b_base.safetensors"
        ]

        cfg["grid_format"] = "png" # Image Format for Grids
        cfg["grid_prevent_empty_spots"] = False # Prevent empty gaps within a grid

        cfg["export_for_4chan"] = False # Save copies of large images as JPG
        cfg["lora_preferred_name"] = "Filename" # When adding to prompt, refer to Lora by

        cfg["extra_options_img2img"] = ["upscaler_for_img2img"] # Settings for img2img (setting entries that also appear in img2img interfaces)
        cfg["hires_fix_show_sampler"] = True # [Hires. fix]: Show checkpoint, sampler, scheduler, and cfg options
        cfg["hires_fix_show_prompts"] = True # [Hires. fix]: Show prompt and negative prompt textboxes

        cfg["ad_save_images_before"] = True # Save images before ADetailer
        cfg["dp_write_raw_template"] = True # Save template to metadata: Write prompt template into the PNG metadata

#        cfg["disabled_extensions"] = ["model-keyword"]

    def update_0_1_0(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.1"

        api_file = "../EasyTools/Civitai/CivitaiApiKey.txt"
        if os.path.exists(api_file):
            with open(api_file, "r", encoding="utf-8") as f:
                cfg["ch_civiai_api_key"] = f.readline().rstrip("\r\n") # API key for authenticating with Civitai (Helper)

        self.backup_styles_csv()

    def update_0_1_1(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.2"

        if "anima_do_reference" not in cfg["extra_options_img2img"]:
            cfg["extra_options_img2img"].append("anima_do_reference") # Settings for img2img (setting entries that also appear in img2img interfaces)

        self.backup_styles_csv()

    def update_0_1_2(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.3"

        cfg["tac_tagFile"] = "danbooru_20250919.csv" # Tag Autocomplete Tag filename
        cfg["tac_translation.translationFile"] = "danbooru_translations_jp.csv" # Tag Autocomplete Translation filename
        cfg["quicksettings_list"] = [
            "tac_tagFile",
        ]

        self.backup_styles_csv()

    def update_0_1_3(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.4"

#        cfg["disabled_extensions"] = [
#            "model-keyword",
#            "sd-forge-negpip",
#        ]

        self.backup_styles_csv()

    def update_0_1_4(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.5"

#        cfg["tac_maxResults"] = "10" # Tag Autocomplete Maximum results

        self.backup_styles_csv()

    def update_0_1_5(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.6"

        cfg["disabled_extensions"] = [
            "model-keyword",
        ]

        self.backup_styles_csv()

    def update_0_1_6(self, cfg):
        cfg["easy_forge_neo_config_version"] = "0.1.7"

        cfg["tac_maxResults"] = 10 # Tag Autocomplete Maximum results

        self.backup_styles_csv()

if __name__ == "__main__":
    forge_config = ForgeNeoConfig(sys.argv[1])
