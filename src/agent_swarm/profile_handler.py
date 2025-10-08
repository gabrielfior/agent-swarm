import os
import yaml
from typing import List, Dict, Any
from pydantic import BaseModel, Field

from agent_swarm.models import Profile


class ProfileHandler:
    def __init__(self, data_dir: str = "src/data"):
        """
        Initialize ProfileHandler with the data directory path.

        Args:
            data_dir: Path to the directory containing YAML profile files
        """
        self.data_dir = data_dir
        self.profiles: List[Profile] = []
        self._load_profiles()

    def _load_profiles(self) -> None:
        """Load all YAML files from the data directory into the profiles list."""
        if not os.path.exists(self.data_dir):
            raise FileNotFoundError(f"Data directory not found: {self.data_dir}")

        yaml_files = [
            f
            for f in os.listdir(self.data_dir)
            if f.endswith(".yaml") or f.endswith(".yml")
        ]

        if not yaml_files:
            raise FileNotFoundError(
                f"No YAML files found in directory: {self.data_dir}"
            )

        for yaml_file in yaml_files:
            file_path = os.path.join(self.data_dir, yaml_file)
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    profile_data = yaml.safe_load(file)
                    if profile_data:  # Only add non-empty profiles
                        # Validate and create Profile instance
                        profile = Profile(**profile_data)
                        self.profiles.append(profile)
            except yaml.YAMLError as e:
                print(f"Error parsing YAML file {yaml_file}: {e}")
            except Exception as e:
                print(f"Error reading file {yaml_file}: {e}")

    def get_profiles(self) -> List[Profile]:
        """Return the list of loaded profiles."""
        return self.profiles

    def get_profile_by_identifier(self, identifier: str) -> Profile | None:
        """
        Get a specific profile by its identifier.

        Args:
            identifier: The profile identifier to search for

        Returns:
            The Profile instance if found, None otherwise
        """
        for profile in self.profiles:
            if profile.profile_identifier == identifier:
                return profile
        return None

    def reload_profiles(self) -> None:
        """Reload all profiles from the data directory."""
        self.profiles.clear()
        self._load_profiles()
