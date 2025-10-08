import os
import yaml
from dotenv import load_dotenv

class ConfigLoader:
    @staticmethod
    def load_env(env_path='.env'):
        load_dotenv(env_path)
        return dict(os.environ)

    @staticmethod
    def load_yaml(yaml_path):
        with open(yaml_path, 'r') as f:
            return yaml.safe_load(f)
